import argparse

parser = argparse.ArgumentParser()
parser.add_argument("komenda")
args = parser.parse_args()

print(f"Wybrales: {args.komenda}!")
