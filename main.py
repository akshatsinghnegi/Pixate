import argparse
import pixate

banner = r"""
██████╗ ██╗██╗  ██╗ █████╗ ████████╗███████╗
██╔══██╗██║╚██╗██╔╝██╔══██╗╚══██╔══╝██╔════╝
██████╔╝██║ ╚███╔╝ ███████║   ██║   █████╗
██╔═══╝ ██║ ██╔██╗ ██╔══██║   ██║   ██╔══╝
██║     ██║██╔╝ ██╗██║  ██║   ██║   ███████╗
╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝   ╚══════╝
"""

parser = argparse.ArgumentParser(description=f"{banner}A Python-based image processing tool that uses K-Means Clustering to transform ordinary images into pixel-art-style images by reducing the number of colours in an image.\nMore help at : https://github.com/akshatsinghnegi/Pixate/blob/master/README.md",formatter_class=argparse.RawDescriptionHelpFormatter)

parser.add_argument("--file",help="File name")
parser.add_argument("--groups", type = int, default = 16,help="No. of groups of same pixel")
parser.add_argument("--iter", type = int, default = 10,help="Accuracy")
parser.add_argument("--format", default = 'png',help="Export file format")

args = parser.parse_args()

file_name = args.file
k = args.groups
iters = args.iter
fmt = args.format
try:
    pixate.autorun(file_name, k, iters, fmt)
    print(f"Success output : compressed.{fmt}")
except:
    print("Error")