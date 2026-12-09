from types import SimpleNamespace

from claw_anything.graders.pinbench_common import PinbenchAdaptedGrader
from claw_anything.models.task import TaskDefinition


class ImageRequiredGrader(PinbenchAdaptedGrader):
    REQUIRE_IMAGE_LOAD = True


def _task() -> TaskDefinition:
    return TaskDefinition.model_validate({"task_id": "test", "task_name": "test", "prompt": {"text": "test"}})


def _grade(media_events=None):
    return ImageRequiredGrader().grade(
        messages=[], dispatches=[], task=_task(), media_events=media_events
    )


def test_image_required_grader_without_media_events_scores_zero_not_nameerror():
    scores = _grade()
    assert scores.completion == 0.0


def test_image_required_grader_scores_loaded_image():
    scores = _grade([SimpleNamespace(modality="image", status="loaded")])
    assert scores.completion == 1.0


def test_image_required_grader_scores_unloaded_image_zero():
    scores = _grade([SimpleNamespace(modality="image", status="failed")])
    assert scores.completion == 0.0
