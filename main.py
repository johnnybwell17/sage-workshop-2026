import cv2
import numpy as np

from waggle.plugin import Plugin


def compute_mean_rgb(image):
    return np.mean(image, axis=(0, 1)).astype(float)


def main():
    # OpenCV loads images in BGR order
    image_bgr = cv2.imread("example.jpg")

    if image_bgr is None:
        raise FileNotFoundError("Could not open example.jpg")

    # Convert BGR to true RGB order
    image_rgb = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)
    mean_rgb = compute_mean_rgb(image_rgb)

    print(f"Mean red:   {mean_rgb[0]:.2f}")
    print(f"Mean green: {mean_rgb[1]:.2f}")
    print(f"Mean blue:  {mean_rgb[2]:.2f}")

    with Plugin() as plugin:
        plugin.publish("color.mean.r", float(mean_rgb[0]))
        plugin.publish("color.mean.g", float(mean_rgb[1]))
        plugin.publish("color.mean.b", float(mean_rgb[2]))


if __name__ == "__main__":
    main()