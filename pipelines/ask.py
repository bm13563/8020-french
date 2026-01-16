from pipelines.base import Pipeline, PipelineStep


def create(args=None):
    steps = {
        "ask": PipelineStep(
            name="ask",
            instruction="ask",
            tool=None,
            next={"default": None}
        ),
    }
    return Pipeline.create("ask", steps, "ask", args)
