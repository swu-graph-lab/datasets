# SWU Graph Lab · Datasets

[浏览数据集 / Browse datasets](https://swu-graph-lab.github.io/datasets/) · [Release v1](https://github.com/swu-graph-lab/datasets/releases/tag/v1)

本仓库整理团队已公开论文代码中的数据版本，并提供独立下载包、来源和校验值。数据名称相同不代表预处理版本相同，请同时核对方法与规模。

Versioned datasets from the lab's public research repositories, with source references and SHA-256 checksums. Match both the method and dataset version when reproducing a result.

## Download / 下载

Python 3.9 or later; no additional packages or API key required.

```bash
git clone https://github.com/swu-graph-lab/datasets.git
cd datasets
python download.py --list
python download.py lnahc-cora-cc --output downloads
# Download every mirrored archive:
python download.py --all --output downloads
```

The downloader verifies SHA-256 and leaves the ZIP intact. Extract the selected archive into its method's repository root; original relative paths are preserved. Refer to that repository for its environment, entry point and citation. No model code, checkpoints or experimental results are included here.

下载脚本自动校验 SHA-256。将选定数据包解压到对应方法的仓库根目录，原始相对路径保持不变；环境与运行方法见相应代码仓库。

## Mirrored data / 独立数据包

| Dataset | Version | Format | Download |
|---|---|---|---|
| Cora · co-citation | [LNAHC](https://github.com/swu-graph-lab/LNAHC/tree/6b823379c25e779413a9b8029c9e86701a0cca7a/dataset/cocitation/cora) | Pickle | [lnahc-cora-cc-v1.zip](https://github.com/swu-graph-lab/datasets/releases/download/v1/lnahc-cora-cc-v1.zip) |
| Citeseer · co-citation | [LNAHC](https://github.com/swu-graph-lab/LNAHC/tree/6b823379c25e779413a9b8029c9e86701a0cca7a/dataset/cocitation/citeseer) | Pickle | [lnahc-citeseer-cc-v1.zip](https://github.com/swu-graph-lab/datasets/releases/download/v1/lnahc-citeseer-cc-v1.zip) |
| Pubmed · co-citation | [LNAHC](https://github.com/swu-graph-lab/LNAHC/tree/6b823379c25e779413a9b8029c9e86701a0cca7a/dataset/cocitation/pubmed) | Pickle | [lnahc-pubmed-cc-v1.zip](https://github.com/swu-graph-lab/datasets/releases/download/v1/lnahc-pubmed-cc-v1.zip) |
| 20News | [LNAHC](https://github.com/swu-graph-lab/LNAHC/tree/6b823379c25e779413a9b8029c9e86701a0cca7a/dataset/20newsW100) | Pickle | [lnahc-20news-v1.zip](https://github.com/swu-graph-lab/datasets/releases/download/v1/lnahc-20news-v1.zip) |
| Mushroom | [LNAHC](https://github.com/swu-graph-lab/LNAHC/tree/6b823379c25e779413a9b8029c9e86701a0cca7a/dataset/Mushroom) | Pickle | [lnahc-mushroom-v1.zip](https://github.com/swu-graph-lab/datasets/releases/download/v1/lnahc-mushroom-v1.zip) |
| NTU2012 | [LNAHC](https://github.com/swu-graph-lab/LNAHC/tree/6b823379c25e779413a9b8029c9e86701a0cca7a/dataset/NTU2012) | Pickle | [lnahc-ntu2012-v1.zip](https://github.com/swu-graph-lab/datasets/releases/download/v1/lnahc-ntu2012-v1.zip) |
| ModelNet40 | [LNAHC](https://github.com/swu-graph-lab/LNAHC/tree/6b823379c25e779413a9b8029c9e86701a0cca7a/dataset/ModelNet40) | Pickle | [lnahc-modelnet40-v1.zip](https://github.com/swu-graph-lab/datasets/releases/download/v1/lnahc-modelnet40-v1.zip) |
| CiteSeer | [AHPP](https://github.com/swu-graph-lab/AHPP/tree/06213c7a3037522fb336e74b290ca30b9fd9a27a/data/CiteSeer) | TXT | [ahpp-citeseer-v1.zip](https://github.com/swu-graph-lab/datasets/releases/download/v1/ahpp-citeseer-v1.zip) |
| Flickr | [AHPP](https://github.com/swu-graph-lab/AHPP/tree/06213c7a3037522fb336e74b290ca30b9fd9a27a/data/Flickr) | TXT | [ahpp-flickr-v1.zip](https://github.com/swu-graph-lab/datasets/releases/download/v1/ahpp-flickr-v1.zip) |
| Amazon | [NCSAC](https://github.com/swu-graph-lab/NCSAC/tree/a58adde9e6e2b1dd69ad9977f41caa15e80d5da5/Datasets/amazon) | TXT | [ncsac-amazon-v1.zip](https://github.com/swu-graph-lab/datasets/releases/download/v1/ncsac-amazon-v1.zip) |
| CoCS | [NCSAC](https://github.com/swu-graph-lab/NCSAC/tree/a58adde9e6e2b1dd69ad9977f41caa15e80d5da5/Datasets/cocs) | TXT | [ncsac-cocs-v1.zip](https://github.com/swu-graph-lab/datasets/releases/download/v1/ncsac-cocs-v1.zip) |
| Cora | [NCSAC](https://github.com/swu-graph-lab/NCSAC/tree/a58adde9e6e2b1dd69ad9977f41caa15e80d5da5/Datasets/cora) | TXT | [ncsac-cora-v1.zip](https://github.com/swu-graph-lab/datasets/releases/download/v1/ncsac-cora-v1.zip) |
| Facebook | [NCSAC](https://github.com/swu-graph-lab/NCSAC/tree/a58adde9e6e2b1dd69ad9977f41caa15e80d5da5/Datasets/facebook) | TXT | [ncsac-facebook-v1.zip](https://github.com/swu-graph-lab/datasets/releases/download/v1/ncsac-facebook-v1.zip) |
| Twitter | [NCSAC](https://github.com/swu-graph-lab/NCSAC/tree/a58adde9e6e2b1dd69ad9977f41caa15e80d5da5/Datasets/twitter) | TXT | [ncsac-twitter-v1.zip](https://github.com/swu-graph-lab/datasets/releases/download/v1/ncsac-twitter-v1.zip) |
| YouTube | [NCSAC](https://github.com/swu-graph-lab/NCSAC/tree/a58adde9e6e2b1dd69ad9977f41caa15e80d5da5/Datasets/youtube) | TXT | [ncsac-youtube-v1.zip](https://github.com/swu-graph-lab/datasets/releases/download/v1/ncsac-youtube-v1.zip) |

## Versions and sources / 版本与来源

- LNAHC: seven processed hypergraphs. The three data files in each package are byte-identical to the public source. The 20News version has four label classes.
- AHPP: the two publicly released bipartite datasets, CiteSeer and Flickr. This is not a release of all datasets evaluated in the paper.
- NCSAC: six community-search datasets. Edge counts in the catalog are unique undirected pairs. Amazon and YouTube contain structure and community labels; the method generates synthetic features from community labels and noise. Feature widths for Cora and CoCS include the source loader's index padding.
- HyperBERT: four upstream text-attributed hypergraph files, linked at a fixed source commit. Statistics are measured from the released files; these are not packaged LATCH inputs. IMDB has 3,939 nodes and 839 hyperedges, distinct from the 2,015-hyperedge version.
- CoDiT: five datasets retrieved by its DGL/OGB loaders; the catalog links the precise loader and source documentation. These are not mirrored ZIP downloads.
- LATCH: code and final preprocessing remain forthcoming. See the [release notice](https://github.com/swu-graph-lab/LATCH).

`catalog.json` records versions, measured statistics, source commits, download modes and checksums. `SHA256SUMS` covers all mirrored ZIP files. Original data files are preserved; packages only add provenance metadata and a short readme. Cite the original dataset source and the relevant method paper when using a processed version. Data remain subject to the terms of their original sources; this collection does not assign a new dataset license.
