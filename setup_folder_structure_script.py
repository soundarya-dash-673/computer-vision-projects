import os

# Define the folder structure
folders = {
    "01_Image_Processing": ["Pencil_Sketch_GUI", "Super_Resolution_DeepLearning", "Artistic_Style_Transfer"],
    "02_Feature_Extraction": ["Contour_Coordinate_Finder", "Object_Size_Measurement", "RGB_Color_Detection"],
    "03_Object_Detection_Recognition": ["Face_Mask_Detection", "License_Plate_OCR_Tesseract",
                                        "Traffic_Sign_Recognition_CNN"],
    "04_Deep_Learning_Classification": ["Handwritten_Digit_Recognition", "Dog_Breed_Transfer_Learning",
                                        "Video_Analysis_LSTM"],
    "05_Medical_Imaging": ["Covid19_Chest_Xray_Detection", "Lung_Cancer_CNN_Detection", "Pneumonia_Detection_DL"],
    "06_Human_Pose_Interaction": ["Hand_Gesture_Brightness_Control", "Drowsiness_Detection_System",
                                  "Mediapipe_Landmarks_Detection"],
    "07_Segmentation": ["UNet_Medical_Segmentation", "Road_Lane_Detection"]
}


def create_structure():
    root_name = "."
    # os.makedirs(root_name, exist_ok=True)

    for category, projects in folders.items():
        category_path = os.path.join(root_name, category)
        os.makedirs(category_path, exist_ok=True)

        # Create Category README
        with open(os.path.join(category_path, "README.md"), "w") as f:
            f.write(
                f"## {category.replace('_', ' ')}\n\nThis folder contains projects related to {category.lower().replace('_', ' ')}.")

        for project in projects:
            project_path = os.path.join(category_path, project)
            os.makedirs(project_path, exist_ok=True)

            # Create Project README
            with open(os.path.join(project_path, "README.md"), "w") as f:
                f.write(f"# {project.replace('_', ' ')}\n\nImplementation details for {project.replace('_', ' ')}.")

            # Create empty placeholder files
            open(os.path.join(project_path, "main.py"), "a").close()
            open(os.path.join(project_path, "requirements.txt"), "a").close()

    print(f"✅ Success! Your structure is ready in: {os.path.abspath(root_name)}")


if __name__ == "__main__":
    create_structure()