# reproducing-cross-lingual-alignment

## Setup the python virtual environment

### For Windows

#### Requirement

uv : can get using winget `winget install astral-sh.uv`

#### Steps

Setup the venv

- `uv venv --python 3.10.14`
- `.\.venv\Scripts\Activate.ps1`

  **For running datavis**

- `pip install datasets pandas matplotlib seaborn jupyter`

  **For running experiment 2: Activation patching**

- `uv pip install transformers datasets nnsight accelerate scipy jupyter python-dotenv huggingface_hub`

# To run Alignment experiment

### Extracted layers
Can be extracted from the data `notebooks\extract-embedded-layers.ipynb`
- However, for simplicity, you can download it using [Google Drive Folder](https://drive.google.com/drive/u/0/folders/1E8KThK_-Mq_WlJfhVeUxBWAw3y0Aj5uA)

### Computed metrics
Can be run with the embedded data using `notebooks\compute-metric-on-embedded-layers.ipynb`
- available alignment_results\Llama3.2-1B

### Analysis notebook

- Run src_analysis\ts_tf_analysis.ipynb with the venv

# To run Alignment experiment

First run `notebooks\experiment-2-activation-patching.ipynb` for mcqa evaluation

Then run 2 files in `Llama3.2-1B Patching Analysis\src`

- compare ts/tf Llama3.2-1B `Patching Analysis\src\compare_ts_tf.py`
- % flip `Llama3.2-1B Patching Analysis\src\flip_percent.py`

<!-- ### For arch linux (ignore this)

#### Requirement

- base-devel
- pyenv

#### Steps

1. Setup venv for running activation patching experiment
   ```bash
   pyenv install 3.10.14
   ~/.pyenv/versions/3.10.14/bin/python -m venv exp2_venv
   pip install -q transformers datasets nnsight accelerate scipy jupyter
   ```
2. Run the file /notebook/activation_patching -->
