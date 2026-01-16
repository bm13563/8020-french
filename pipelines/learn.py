from pipelines.base import Pipeline, PipelineStep, cleanup_all_pipeline_states
from hooks.get_word_data import get_word_data
from hooks.get_user_profile_summary import get_user_profile_summary
from hooks.get_user_context import get_user_context


def create(scenario=None):
    cleanup_all_pipeline_states()
    args = {"scenario": scenario} if scenario else {}
    steps = {
        "start_session": PipelineStep(
            name="start_session",
            instruction="start_session",
            next={"default": "plan_lesson"}
        ),
        "plan_lesson": PipelineStep(
            name="plan_lesson",
            instruction="plan_lesson",
            hooks=[get_user_profile_summary, get_user_context],
            # use_subagent=True,
            next={"default": "choose_words"}
        ),
        "choose_words": PipelineStep(
            name="choose_words",
            instruction="choose_words",
            hooks=[get_word_data],
            # use_subagent=True,
            next={"default": "setup_tutor"}
        ),
        "setup_tutor": PipelineStep(
            name="setup_tutor",
            instruction="setup_tutor",
            tool=None,
            next={"default": None}
        ),
    }
    return Pipeline.create("learn", steps, "start_session", args)
