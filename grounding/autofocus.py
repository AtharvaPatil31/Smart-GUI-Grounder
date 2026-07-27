from grounding.parser import parse_coordinates
from utils.taskbar_crop import crop_taskbar


def refine_prediction(grounder, image_path, instruction, _unused):

    # Crop only the taskbar
    taskbar_path, offset_y = crop_taskbar(image_path)

    print("\n🖼️  Taskbar cropped")

    # Ask model ONLY on taskbar image
    prediction = grounder.ground_crop(
        taskbar_path,
        instruction,
    )

    print("\nRAW TASKBAR PREDICTION:", prediction)

    x, y = parse_coordinates(prediction, taskbar_path)

    # Convert back to full-screen coordinates
    final_x = x
    final_y = offset_y + y

    return final_x, final_y