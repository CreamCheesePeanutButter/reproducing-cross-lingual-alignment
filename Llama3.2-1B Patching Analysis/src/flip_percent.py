import json
from pathlib import Path
import matplotlib.pyplot as plt

ROOT_FOLDER = Path(__file__).resolve().parent.parent
DATA_FOLDER = Path(__file__).resolve().parent.parent / 'data'
PATCHING_FOLDER = Path(__file__).resolve().parent.parent / 'patching_data'

def readFile(file_path):
    if file_path is None:
        return []
    
    data = []

    with open(file_path, 'r', encoding = 'utf-8') as file:
        for line in file:
            data.append(json.loads(line))

    return data

def getCorrect(file_path):
    # Read from original results
    data = readFile(file_path)

    # Construct dictionary of correct answers
    out = {}
    for result in data:
        selected_logits = result['selected_logits']
        out[result['idx']] = {
            'correct': result['correct_ans'], 
            'initial': selected_logits.index(max(selected_logits))
        }

    return out

def getLogitsAndPercentFlip(patching_data, correct_answers):
    accuracy_per_layer = {}
    correct_logits_per_layer = {}
    initial_logits_per_layer = {}
    
    for result in patching_data:
        sample_idx = result['sample_idx']
        logits = result['logits']
        layer_idx = result['layer_idx']

        # Skip running samples not in original data
        if sample_idx not in correct_answers:
            continue

        # Highest logit is the predicted answer
        correct_idx = correct_answers[sample_idx]['correct']
        initial_idx = correct_answers[sample_idx]['initial']
        prediction = logits.index(max(logits))

        # Initialize list if it doesn't exist
        if layer_idx not in accuracy_per_layer:
            accuracy_per_layer[layer_idx] = []
            correct_logits_per_layer[layer_idx] = []
            initial_logits_per_layer[layer_idx] = []

        # Save whether the prediction was correct by layer, and the predicted logits of the correct and predicted answer
        accuracy_per_layer[layer_idx].append(prediction == correct_idx)
        correct_logits_per_layer[layer_idx].append(logits[correct_idx])
        initial_logits_per_layer[layer_idx].append(logits[initial_idx])

    # Calculate the average value of the correct logits for each layer
    correct_logits = []
    for correct in correct_logits_per_layer.values():
        correct_logits.append(sum(correct) / len(correct))

    # Calculate the average value of the initial logits for each layer
    initial_logits = []
    for initial in initial_logits_per_layer.values():
        initial_logits.append(sum(initial) / len(initial))

    # Calculate the average percent flip for each layer
    percent_flips = []
    for accuracy in accuracy_per_layer.values():
        percent_flips.append(sum(accuracy) / len(accuracy) * 100.0)

    # Return x axis and y axis (layer numbers and percentage of flips)
    return list(accuracy_per_layer.keys()), correct_logits, initial_logits, percent_flips
        
def plot(data_path, patching_path, save_path = None, language = None):
    correct_answers = getCorrect(data_path)
    patching_data = readFile(patching_path)

    # Get logits and % flips
    layers, correct_logits, initial_logits, flips = getLogitsAndPercentFlip(patching_data, correct_answers)

    # Two different axes on one graph
    fig, axis1 = plt.subplots()
    axis2 = axis1.twinx()
    axis1.set_zorder(axis2.zorder + 1)
    axis1.patch.set_visible(False)

    # Plot correct logits, initial logits, and % flips
    axis1.plot(
        layers,
        correct_logits,
        label='Correct Answer',
        marker='o',
        color='#009447'
    )
    axis1.plot(
        layers,
        initial_logits,
        label='Initial Pred.',
        marker='s',
        color='#CF2222'
    )
    axis2.bar(
        layers,
        flips,
        label='Flip %',
        color='#6FC8CD'
    )

    # Labels
    axis1.set_xlabel('Patched Layer')
    axis1.set_ylabel('Mean logits')
    if language:
        axis1.set_title(language)

    # Plot config
    axis1.grid(True, linestyle='-')
    fig.legend(loc='upper left')
    plt.tight_layout()

    # Save and show
    if save_path:
        plt.savefig(save_path)
    plt.show()

plot(DATA_FOLDER / 'xstorycloze' / 'xstorycloze_eval_Llama3.2-1B_es_AB.jsonl',
     PATCHING_FOLDER / 'eval' / 'xstorycloze_eval_Llama3.2-1B_ECtoXW_lasttoken_en_AB_es_AB.jsonl',
     save_path=ROOT_FOLDER / 'figs' / 'xstorycloze' / 'es',
     language='Spanish')

plot(DATA_FOLDER / 'xstorycloze' / 'xstorycloze_eval_Llama3.2-1B_hi_AB.jsonl',
     PATCHING_FOLDER / 'eval' / 'xstorycloze_eval_Llama3.2-1B_ECtoXW_lasttoken_en_AB_hi_AB.jsonl',
     save_path=ROOT_FOLDER / 'figs' / 'xstorycloze' / 'hi',
     language='Hindi')

plot(DATA_FOLDER / 'xcopa' / 'xcopa_eval_Llama3.2-1B_it_AB.jsonl',
     PATCHING_FOLDER / 'eval' / 'xcopa_eval_Llama3.2-1B_ECtoXW_lasttoken_en_AB_it_AB.jsonl',
     save_path=ROOT_FOLDER / 'figs' / 'xcopa' / 'it',
     language='Italian')

plot(DATA_FOLDER / 'xcopa' / 'xcopa_eval_Llama3.2-1B_th_AB.jsonl',
     PATCHING_FOLDER / 'eval' / 'xcopa_eval_Llama3.2-1B_ECtoXW_lasttoken_en_AB_th_AB.jsonl',
     save_path=ROOT_FOLDER / 'figs' / 'xcopa' / 'th',
     language='Thai')