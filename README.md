# Pixate

A Python-based image processing tool that uses **K-Means Clustering** to transform ordinary images into pixel-art-style images by reducing the number of colours in an image.

## 📌 Project Overview

This project uses the K-Means clustering algorithm to reduce the colour palette of an image, creating a pixelated or posterized visual effect.

K-Means groups similar pixel colours into clusters and replaces each pixel's original colour with the colour of its assigned cluster's centroid.

By controlling the number of clusters (`K`), you can control the number of distinct colours in the resulting image.

## ⚙️ How It Works

The program follows these steps:

1. **Image Loading:** Reads the input image using Python image-processing libraries.
2. **Pixel Extraction:** Converts the image into a collection of RGB pixel values.
3. **K-Means Clustering:** Groups pixels with similar RGB values into `K` clusters.
4. **Colour Replacement:** Replaces each pixel's colour with its corresponding cluster centroid.
5. **Image Reconstruction:** Reshapes the processed pixel array back into the original image dimensions.
6. **Image Export:** Saves the resulting image.

## 🧠 Understanding K-Means

K-Means is an unsupervised machine learning algorithm that divides data points into `K` clusters based on their similarity.

In this project, each pixel is treated as a data point with three features:

- Red (R)
- Green (G)
- Blue (B)

The algorithm minimizes the within-cluster sum of squared distances:

\[
J = \sum_{i=1}^{K}\sum_{x \in C_i} ||x-\mu_i||^2
\]

Where:
- `K` = Number of clusters
- `Cᵢ` = Pixels belonging to cluster i
- `μᵢ` = Centroid of cluster i

## 🛠️ Technologies Used

- Python
- NumPy
- Matplotlib
- Scikit-learn
- Pillow (PIL)

## 📥 Installation

Clone the repository:

```bash
git clone <repository-url>
cd <repository-name>
```

Install the required libraries:

```bash
pip install numpy matplotlib scikit-learn pillow
```

## 🚀 Usage

Run the Python program:

```bash
python main.py --help
```

Use the available command-line arguments to specify the input image, output location, and number of colour clusters.

Example:

```bash
python main.py --input image.jpg --output pixelated.png --clusters 8
```

*Note: Adjust the argument names according to your implementation.*

## 🖼️ Results

The output depends on the selected number of clusters.

| Number of clusters | Expected effect |
|---|---|
| K = 4 | Very limited colour palette |
| K = 8 | More colour variation |
| K = 16 | Greater colour detail |
| K = 32 | More subtle colour reduction |

## 🔮 Future Improvements

- [ ] Add adjustable pixel block size.
- [ ] Add a graphical user interface.
- [ ] Support batch image processing.
- [ ] Add different clustering algorithms.
- [ ] Allow users to preview results before exporting.
- [ ] Optimize processing for large images.

## 📚 Learning Outcomes

Through this project, I explored:

- Unsupervised machine learning.
- K-Means clustering and centroid optimization.
- Image manipulation using NumPy.
- RGB colour representation.
- Command-line argument handling using `argparse`.
- Applying machine learning algorithms to practical image-processing problems.

## 📄 License

This project is open-source and available under the MIT License.
