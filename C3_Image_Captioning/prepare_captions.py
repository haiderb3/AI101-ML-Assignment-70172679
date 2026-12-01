"""Convert Flickr8k.token.txt (original release) into the Kaggle `captions.txt` format.

Usage: python prepare_captions.py Flickr8k.token.txt Images captions.txt

Each line of the token file is "<image>#<k>\t<caption>". Only captions whose image file
exists in the image folder are kept, which yields 8,091 images x 5 = 40,455 captions,
identical in content to the Kaggle dataset adityajn105/flickr8k.
"""
import csv
import os
import sys


def main(token_path: str, image_dir: str, out_path: str) -> None:
    images = set(os.listdir(image_dir))
    kept, dropped = 0, 0
    with open(token_path, encoding="utf-8") as fin, open(out_path, "w", newline="", encoding="utf-8") as fout:
        writer = csv.writer(fout)
        writer.writerow(["image", "caption"])
        for line in fin:
            line = line.rstrip("\n")
            if not line:
                continue
            key, caption = line.split("\t", 1)
            image = key.split("#")[0]
            if image in images:
                writer.writerow([image, caption.strip()])
                kept += 1
            else:
                dropped += 1
    print(f"kept {kept} captions, dropped {dropped} (image file missing)")


if __name__ == "__main__":
    main(*sys.argv[1:4])
