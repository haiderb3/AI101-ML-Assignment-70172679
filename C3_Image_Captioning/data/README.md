# Data — C3 Flickr8k

Images and captions are **not** committed. The notebook expects the Kaggle layout:

```
C3_Image_Captioning/data/
├── Images/          # 8,091 .jpg files
└── captions.txt     # header "image,caption", 40,455 rows (5 per image)
```

## Option 1 — Kaggle (official source for this assignment)

```bash
kaggle datasets download -d adityajn105/flickr8k --unzip -p C3_Image_Captioning/data/
```

Page: https://www.kaggle.com/datasets/adityajn105/flickr8k

## Option 2 — GitHub mirror (used for the reported run, Kaggle was unreachable)

```bash
cd C3_Image_Captioning/data
curl -L -O https://github.com/jbrownlee/Datasets/releases/download/Flickr8k/Flickr8k_Dataset.zip
curl -L -O https://github.com/jbrownlee/Datasets/releases/download/Flickr8k/Flickr8k_text.zip
unzip -q Flickr8k_Dataset.zip && mv Flicker8k_Dataset Images
unzip -q Flickr8k_text.zip Flickr8k.token.txt
python ../prepare_captions.py Flickr8k.token.txt Images captions.txt
```

`prepare_captions.py` (in the task folder) converts `Flickr8k.token.txt` into the Kaggle `captions.txt`
format and keeps only captions whose image file exists (the token file lists one extra image that is not
in the image archive), giving the same 8,091 images × 5 = 40,455 captions as the Kaggle version.

## Pretrained encoder weights
The frozen encoder is EfficientNet-B0 (ImageNet) from the `efficientnet_pytorch` package; its weights
are downloaded automatically from the package's GitHub release on first use (~21 MB).

## Citation
M. Hodosh, P. Young, J. Hockenmaier, "Framing Image Description as a Ranking Task: Data, Models and
Evaluation Metrics," *Journal of Artificial Intelligence Research* 47:853–899, 2013.
