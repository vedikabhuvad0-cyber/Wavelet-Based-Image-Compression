# Wavelet-Based Image Compression Engine

## Project Description
This project implements a Wavelet-Based Image Compression Engine using Python. It uses the Haar Discrete Wavelet Transform (DWT) to reduce image details and reconstruct compressed images.

## Features
- Haar 2D Discrete Wavelet Transform
- Image coefficient thresholding
- Inverse Wavelet Transform
- Image reconstruction
- PSNR calculation
- Compression Ratio calculation
- Simple Tkinter GUI
- Supports testing with Flower, Cat and Nature images

## Technologies Used
- Python
- OpenCV
- PyWavelets
- NumPy
- Matplotlib
- Pillow
- Tkinter

## Project Structure
- `main.py` – Main Python GUI application
- `images/` – Input images
- `compressed/` – Compressed output images
- `README.md` – Project information
- `requirements.txt` – Required Python libraries

## How to Run

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python main.py
```

## Evaluation
The project evaluates image compression using:
- Peak Signal-to-Noise Ratio (PSNR)
- Compression Ratio
- Original and compressed image sizes

## Conclusion
This project demonstrates image compression using Wavelet Transform and image reconstruction with quality evaluation.