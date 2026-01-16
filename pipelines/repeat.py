from pipelines.base import Pipeline, PipelineStep


def create(args=None):
    steps = {
        "repeat": PipelineStep(
            name="repeat",
            instruction="repeat",
            tool=None,
            next={"default": None}
        ),
    }
    return Pipeline.create("repeat", steps, "repeat", args)
