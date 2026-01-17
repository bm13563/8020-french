import json
import sys

from pipelines.base import Pipeline
from tools.start_session import start_session
from tools.plan_lesson import plan_lesson
from tools.choose_words import choose_words
from tools.review_words import review_words
from tools.speak import speak
from tools.record_answer import record_answer
from tools.log_session import log_session
from tools.promote_to_core import promote_to_core
from tools.update_user_profile import update_user_profile
from tools.plan_next_scenario import plan_next_scenario
from tools.log_user_question import log_user_question
from tools.write_session_recap import write_session_recap
from tools.write_dictionary import write_dictionary


# Tool registry: name -> {function, description, inputSchema, pipeline}
# pipeline is optional - only set for tools that are part of a pipeline
TOOLS = {
    "start_session": {
        "function": start_session,
        "description": "Start a new French lesson session",
        "pipeline": "learn",
        "inputSchema": {
            "type": "object",
            "properties": {
                "scenario": {
                    "type": "string",
                    "description": "Optional scenario for the lesson (e.g. 'ordering coffee in a cafe')"
                }
            }
        }
    },
    "plan_lesson": {
        "function": plan_lesson,
        "description": "Plan a French lesson with scenarios and scenes",
        "pipeline": "learn",
        "inputSchema": {
            "type": "object",
            "properties": {
                "scenario": {"type": "string", "description": "The scenario title"},
                "context": {"type": "string", "description": "Context explaining the scenario"},
                "concepts": {"type": "array", "items": {"type": "string"}, "description": "List of concepts to teach"},
                "scene_1_title": {"type": "string"},
                "scene_1_situation": {"type": "string"},
                "scene_1_goal": {"type": "string"},
                "scene_2_title": {"type": "string"},
                "scene_2_situation": {"type": "string"},
                "scene_2_goal": {"type": "string"},
                "scene_3_title": {"type": "string"},
                "scene_3_situation": {"type": "string"},
                "scene_3_goal": {"type": "string"}
            },
            "required": ["scenario", "context", "concepts", "scene_1_title", "scene_1_situation", "scene_1_goal", "scene_2_title", "scene_2_situation", "scene_2_goal", "scene_3_title", "scene_3_situation", "scene_3_goal"]
        }
    },
    "choose_words": {
        "function": choose_words,
        "description": "Select French vocabulary for a lesson based on the lesson plan",
        "pipeline": "learn",
        "inputSchema": {
            "type": "object",
            "properties": {
                "vocabulary": {
                    "type": "array",
                    "description": "List of French words/phrases for the lesson",
                    "items": {
                        "type": "object",
                        "properties": {
                            "french": {"type": "string", "description": "The French word or phrase"},
                            "english": {"type": "string", "description": "English translation"},
                            "status": {"type": "string", "enum": ["core", "existing", "new"], "description": "Whether this is a core word, existing word, or new word"},
                            "conjugations": {
                                "type": "object",
                                "description": "For verbs: the three conjugations",
                                "properties": {
                                    "je": {"type": "string"},
                                    "vous": {"type": "string"},
                                    "il_elle_on": {"type": "string"}
                                }
                            },
                            "uses": {"type": "integer", "description": "Number of times this word has been used (for existing words)"},
                            "note": {"type": "string", "description": "Optional teaching note for this word"}
                        },
                        "required": ["french", "english", "status"]
                    }
                },
                "phrases": {
                    "type": "array",
                    "description": "Key phrases the user should learn",
                    "items": {
                        "type": "object",
                        "properties": {
                            "french": {"type": "string", "description": "The French phrase"},
                            "english": {"type": "string", "description": "English translation"},
                            "scene": {"type": "integer", "description": "Which scene this phrase is for (1, 2, or 3)"},
                            "concepts": {"type": "array", "items": {"type": "string"}, "description": "Which concepts this phrase teaches"}
                        },
                        "required": ["french", "english", "scene"]
                    }
                },
                "notes": {
                    "type": "array",
                    "description": "Teaching notes for the tutor",
                    "items": {"type": "string"}
                }
            },
            "required": ["vocabulary", "phrases", "notes"]
        }
    },
    "review_words": {
        "function": review_words,
        "description": "Review vocabulary selection for 8020 compliance",
        "pipeline": "learn",
        "inputSchema": {
            "type": "object",
            "properties": {
                "approved": {
                    "type": "boolean",
                    "description": "True if vocabulary passes review, False if it needs revision"
                },
                "violations": {
                    "type": "array",
                    "description": "List of specific violations found (if not approved)",
                    "items": {"type": "string"}
                },
                "feedback": {
                    "type": "string",
                    "description": "Specific feedback for fixing the issues"
                }
            },
            "required": ["approved"]
        }
    },
    "speak": {
        "function": speak,
        "description": "Speak French text aloud using TTS. Call with no text to repeat the last audio.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "text": {
                    "type": "string",
                    "description": "French text to speak. Omit to repeat the last spoken text."
                }
            }
        }
    },
    "record_answer": {
        "function": record_answer,
        "description": "Record the user's answer to a scene question.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "question_french": {
                    "type": "string",
                    "description": "The French question that was asked"
                },
                "answer_french": {
                    "type": "string",
                    "description": "The user's French answer"
                },
                "correct": {
                    "type": "boolean",
                    "description": "Whether the answer was correct"
                },
                "notes": {
                    "type": "string",
                    "description": "Brief notes on the answer (<30 words). Optional."
                }
            },
            "required": ["question_french", "answer_french", "correct"]
        }
    },
    "log_session": {
        "function": log_session,
        "description": "Complete a session by logging difficulty and words used by the user.",
        "pipeline": "done",
        "inputSchema": {
            "type": "object",
            "properties": {
                "difficulty": {
                    "type": "string",
                    "enum": ["too easy", "just right", "too hard"],
                    "description": "User's difficulty rating for the session"
                },
                "words": {
                    "type": "array",
                    "description": "Words used by the user in their answers",
                    "items": {
                        "type": "object",
                        "properties": {
                            "french": {
                                "type": "string",
                                "description": "The French word or phrase"
                            },
                            "english": {
                                "type": "string",
                                "description": "English translation"
                            }
                        },
                        "required": ["french", "english"]
                    }
                }
            }
        }
    },
    "promote_to_core": {
        "function": promote_to_core,
        "description": "Promote words to core vocabulary status.",
        "pipeline": "done",
        "inputSchema": {
            "type": "object",
            "properties": {
                "words": {
                    "type": "array",
                    "description": "List of French words/phrases to promote to core",
                    "items": {"type": "string"}
                }
            },
            "required": ["words"]
        }
    },
    "update_user_profile": {
        "function": update_user_profile,
        "description": "Update the rolling user profile with strengths, weaknesses, and notes.",
        "pipeline": "done",
        "inputSchema": {
            "type": "object",
            "properties": {
                "strengths": {
                    "type": "string",
                    "description": "What the user does well (~100-150 words)"
                },
                "weaknesses": {
                    "type": "string",
                    "description": "Areas needing work (~100-150 words)"
                },
                "notes": {
                    "type": "string",
                    "description": "Other observations - learning style, interests, pace (~100-150 words)"
                }
            },
            "required": ["strengths", "weaknesses", "notes"]
        }
    },
    "plan_next_scenario": {
        "function": plan_next_scenario,
        "description": "Plan the next scenario in the learning trajectory.",
        "pipeline": "done",
        "inputSchema": {
            "type": "object",
            "properties": {
                "scenario_english": {
                    "type": "string",
                    "description": "The scenario title in English (e.g. 'Returning a faulty item at a shop')"
                }
            },
            "required": ["scenario_english"]
        }
    },
    "log_user_question": {
        "function": log_user_question,
        "description": "Log a #ask interaction where the user asked a question during a lesson.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "user_question": {
                    "type": "string",
                    "description": "The question the user asked (e.g. 'how do I pronounce l'addition?')"
                },
                "agent_answer": {
                    "type": "string",
                    "description": "The agent's response to the question"
                }
            },
            "required": ["user_question", "agent_answer"]
        }
    },
    "write_session_recap": {
        "function": write_session_recap,
        "description": "Write a session recap to a markdown file in the lessons folder.",
        "pipeline": "done",
        "inputSchema": {
            "type": "object",
            "properties": {
                "recap_markdown": {
                    "type": "string",
                    "description": "The markdown content for the session recap"
                }
            },
            "required": ["recap_markdown"]
        }
    },
    "write_dictionary": {
        "function": write_dictionary,
        "description": "Write the full dictionary and core words to markdown files in the lessons folder.",
        "pipeline": "done",
        "inputSchema": {
            "type": "object",
            "properties": {}
        }
    }
}


def execute_tool(tool_name: str, arguments: dict) -> dict:
    """
    Execute a tool and advance its pipeline if applicable.
    Returns {result, next_step} where next_step may be None.
    """
    tool_config = TOOLS[tool_name]

    # Execute the tool function
    result = tool_config["function"](**arguments)

    # If tool is part of a pipeline, advance it
    next_step = None
    pipeline_name = tool_config.get("pipeline")
    if pipeline_name:
        pipeline = Pipeline.load(pipeline_name)
        if pipeline:
            next_step = pipeline.advance(result)

    return {
        "result": result,
        "next_step": next_step
    }


def handle_request(request):
    method = request.get("method")
    params = request.get("params", {})
    request_id = request.get("id")

    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "8020-french", "version": "0.1.0"}
            }
        }

    elif method == "notifications/initialized":
        return None

    elif method == "tools/list":
        tool_list = [
            {
                "name": name,
                "description": config["description"],
                "inputSchema": config["inputSchema"]
            }
            for name, config in TOOLS.items()
        ]
        return {
            "jsonrpc": "2.0",
            "id": request_id,
            "result": {"tools": tool_list}
        }

    elif method == "tools/call":
        tool_name = params.get("name")
        arguments = params.get("arguments", {})

        if tool_name not in TOOLS:
            return {
                "jsonrpc": "2.0",
                "id": request_id,
                "error": {"code": -32601, "message": f"Unknown tool: {tool_name}"}
            }

        try:
            response = execute_tool(tool_name, arguments)
            return {
                "jsonrpc": "2.0",
                "id": request_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps(response)}]
                }
            }
        except Exception as e:
            return {
                "jsonrpc": "2.0",
                "id": request_id,
                "result": {
                    "content": [{"type": "text", "text": str(e)}],
                    "isError": True
                }
            }

    return {
        "jsonrpc": "2.0",
        "id": request_id,
        "error": {"code": -32601, "message": f"Unknown method: {method}"}
    }


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue

        try:
            request = json.loads(line)
            response = handle_request(request)
            if response:
                print(json.dumps(response), flush=True)
        except json.JSONDecodeError:
            error_response = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32700, "message": "Parse error"}
            }
            print(json.dumps(error_response), flush=True)


if __name__ == "__main__":
    main()
