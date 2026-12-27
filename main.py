import argparse
import pixate

parser = argparse.ArgumentParser()

parser.add_argument("--file")
parser.add_argument("--groups", type = int, default = 16)
parser.add_argument("--iter", type = int, default = 10)
parser.add_argument("--format", default = 'png')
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