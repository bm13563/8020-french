from pipelines.base import Pipeline, PipelineStep
from hooks.get_session_answers import get_session_answers
from hooks.get_word_data import get_word_data
from hooks.get_trajectory_data import get_trajectory_data
from hooks.get_user_profile import get_user_profile
from hooks.get_user_questions import get_user_questions
from hooks.get_user_context import get_user_context
from hooks.get_session_recap_data import get_session_recap_data


def create(difficulty=None):
    args = {"difficulty": difficulty} if difficulty else {}
    steps = {
        "log_session": PipelineStep(
            name="log_session",
            instruction="log_session",
            hooks=[get_session_answers],
            next={"default": "review_vocabulary"}
        ),
        "review_vocabulary": PipelineStep(
            name="review_vocabulary",
            instruction="review_vocabulary",
            tool="promote_to_core",
            hooks=[get_word_data],
            next={"default": "update_user_profile"}
        ),
        "update_user_profile": PipelineStep(
            name="update_user_profile",
            instruction="update_user_profile",
            hooks=[get_user_profile, get_user_questions],
            next={"default": "plan_next_scenario"}
        ),
        "plan_next_scenario": PipelineStep(
            name="plan_next_scenario",
            instruction="plan_next_scenario",
            hooks=[get_trajectory_data, get_user_context],
            next={"default": "write_session_recap"}
        ),
        "write_session_recap": PipelineStep(
            name="write_session_recap",
            instruction="write_session_recap",
            hooks=[get_session_recap_data],
            next={"default": "write_dictionary"}
        ),
        "write_dictionary": PipelineStep(
            name="write_dictionary",
            instruction="write_dictionary",
            next={"default": None}
        ),
    }
    return Pipeline.create("done", steps, "log_session", args)
