from __future__ import annotations
import json
import pickle
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Dict, List, Optional

import utils

STATE_DIR = Path(__file__).parent.parent


def cleanup_all_pipeline_states():
    """Remove all pipeline state files. Call this when starting a new session."""
    for state_file in STATE_DIR.glob("*_pipeline_state.pkl"):
        state_file.unlink()


@dataclass
class PipelineStep:
    name: str
    instruction: str
    next: dict = field(default_factory=lambda: {"default": None})
    tool: Optional[str] = None
    hooks: List[Callable] = field(default_factory=list)
    use_subagent: bool = False

    def __post_init__(self):
        if self.tool is None:
            self.tool = self.name

    def resolve_next(self, tool_result: dict) -> Optional[str]:
        if "field" in self.next:
            field_value = tool_result.get(self.next["field"])
            for route in self.next["routes"]:
                if field_value == route["equals"]:
                    return route["goto"]
        return self.next["default"]

    def get_instruction(self) -> str:
        return utils.read_markdown(f'instructions/{self.instruction}.md')

    def get_hook_data(self) -> list:
        if not self.hooks:
            return []
        return [hook() for hook in self.hooks]


class Pipeline:
    def __init__(self, name: str, steps: Dict[str, PipelineStep], start_step: str, args: dict = None):
        self.name = name
        self.args = args or {}
        self.steps = steps
        self.current_step = start_step

    @classmethod
    def load(cls, name: str) -> Optional[Pipeline]:
        state_file = STATE_DIR / f"{name}_pipeline_state.pkl"
        if state_file.exists():
            with open(state_file, "rb") as f:
                return pickle.load(f)
        return None

    @classmethod
    def create(cls, name: str, steps: Dict[str, PipelineStep], start_step: str, args: dict = None) -> Pipeline:
        existing = cls.load(name)
        if existing:
            if args:
                existing.args.update(args)
                existing.save()
            return existing
        return cls(name, steps, start_step, args)

    def start(self) -> dict:
        self.save()
        step = self.steps[self.current_step]
        context = self._build_context(step)
        return {
            "hookSpecificOutput": {
                "hookEventName": "UserPromptSubmit",
                "additionalContext": context
            }
        }

    def advance(self, tool_result: dict) -> Optional[dict]:
        current = self.steps[self.current_step]
        next_step_name = current.resolve_next(tool_result)

        if next_step_name is None:
            self._reset()
            return None

        self.current_step = next_step_name
        step = self.steps[self.current_step]
        context = self._build_context(step, previous_result=tool_result)
        self.save()

        return {
            "context": context,
            "use_subagent": step.use_subagent
        }

    def _build_context(self, step: PipelineStep, previous_result: dict = None) -> str:
        sections = []

        if previous_result:
            sections.append(f"[Previous Step Output]\n{json.dumps(previous_result, indent=2)}")

        sections.append(f"[Current Step]\n{step.name}")

        if self.args:
            sections.append(f"[Args]\n{json.dumps(self.args, indent=2)}")

        hook_data = step.get_hook_data()
        if hook_data:
            sections.append(f"[Data]\n{hook_data}")

        sections.append(f"[Instructions]\n{step.get_instruction()}")

        context = "\n\n".join(sections)

        if step.use_subagent:
            return f"""[SUBAGENT REQUIRED]

Spawn a Task with subagent_type="general-purpose", model="opus", max_turns=2, and the following prompt:

---
{context}

## CRITICAL: Return the full tool response

After calling the tool, you MUST return the COMPLETE tool response as your output. Copy the entire JSON response exactly as returned by the tool - do not summarize, paraphrase, or omit any part of it. The response contains data needed for the next step.
---"""

        return context

    def save(self) -> Pipeline:
        state_file = STATE_DIR / f"{self.name}_pipeline_state.pkl"
        with open(state_file, "wb") as f:
            pickle.dump(self, f)
        return self

    def _reset(self):
        state_file = STATE_DIR / f"{self.name}_pipeline_state.pkl"
        if state_file.exists():
            state_file.unlink()
