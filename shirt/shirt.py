import sys
from PIL import Image, ImageOps


def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")

    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    valid_extensions = [".jpg", ".jpeg", ".png"]

    input_extension = get_extension(input_file)
    output_extension = get_extension(output_file)

    if input_extension not in valid_extensions:
        sys.exit("Invalid input")

    if output_extension not in valid_extensions:
        sys.exit("Invalid output")

    if input_extension != output_extension:
        sys.exit("Input and output have different extensions")

    try:
        shirt = Image.open("shirt.png")
        photo = Image.open(input_file)
    except FileNotFoundError:
        sys.exit("Input does not exist")

    photo = ImageOps.fit(photo, shirt.size)

    photo.paste(shirt, shirt)
    photo.save(output_file)


def get_extension(filename):
    filename = filename.lower()

    if filename.endswith(".jpg"):
        return ".jpg"
    elif filename.endswith(".jpeg"):
        return ".jpeg"
    elif filename.endswith(".png"):
        return ".png"
    else:
        return ""


if __name__ == "__main__":
    main()
