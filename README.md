# Pixate

A Python-based image processing tool that uses **K-Means Clustering** to transform ordinary images into pixel-art-style images by reducing the number of colours in an image.

## 📌 Project Overview

This project uses the K-Means clustering algorithm to reduce the colour palette of an image, creating a pixelated or posterized visual effect.

K-Means groups similar pixel colours into clusters and replaces each pixel's original colour with the colour of its assigned cluster's centroid.

By controlling the number of clusters (groups), you can control the number of distinct colours in the resulting image.

<img width="1920" height="1080" alt="compressed" src="https://github.com/user-attachments/assets/3a7ecb34-17cd-4ab4-984f-85ced759685c" />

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

## 🛠️ Technologies Used

- Python
- NumPy
- Matplotlib

## 📥 Installation

Clone the repository:

```bash
git clone https://github.com/akshatsinghnegi/Pixate.git
cd Pixate
```

Install the required libraries:

```bash
pip install numpy matplotlib 
```

## 🚀 Usage

Run the Python program:

```bash
python main.py --help
```

Use the available command-line arguments to specify the input image, output location, and number of colour clusters.

Example:

```bash
 python main.py --file img4.jpeg --groups 32 --iter 10 --format png
```

*Note: Adjust the argument names according to your implementation.*

## 🖼️ Results
Orignal image :
<img width="1600" height="953" alt="img4" src="https://github.com/user-attachments/assets/2035f47e-a244-4dda-bcca-4de316a75e76" />

Pixated image :
<img width="1600" height="953" alt="compressed" src="https://github.com/user-attachments/assets/49d6a101-03c9-4e87-8ce0-0ce7030918b7" />


Orignal image :
<img width="501" height="550" alt="image" src="https://github.com/user-attachments/assets/f2ff8ae0-15fa-46a9-b53b-033c7a7a7866" />

Pixated image :
<img width="501" height="550" alt="compressed2" src="https://github.com/user-attachments/assets/0c68eb65-d9fb-4d3b-a560-cef1e6f60b02" />

The output depends on the selected number of clusters.

| Number of clusters | Expected effect |
|---|---|
| groups = 4 | Very limited colour palette |
| groups = 8 | More colour variation |
| groups = 16 | Greater colour detail |
| groups = 32 | More subtle colour reduction |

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
