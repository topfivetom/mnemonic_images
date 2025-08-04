# Mnemonic Major System Phrase Generator
# Converts numbers into grammatically valid phrases using the Mnemonic Major System
# Single-digit: single word; multi-digit: phrases or sentences
# Accepts a number as a command-line argument

import random
import argparse

# Word dictionary based on Mnemonic Major System (from Wikipedia)
word_dict = {
    # Single-digit mappings (nouns, verbs, adjectives)
    '0': [('noun', 'sauce'), ('verb', 'sew'), ('adjective', 'easy')],
    '1': [('noun', 'hat'), ('verb', 'hate'), ('adjective', 'hot')],
    '2': [('noun', 'hen'), ('verb', 'know'), ('adjective', 'new')],
    '3': [('noun', 'home'), ('verb', 'aim'), ('adjective', 'yummy')],
    '4': [('noun', 'arrow'), ('verb', 'row'), ('adjective', 'hairy')],
    '5': [('noun', 'whale'), ('verb', 'heal'), ('adjective', 'oily')],
    '6': [('noun', 'shoe'), ('verb', 'chew'), ('adjective', 'itchy')],
    '7': [('noun', 'cow'), ('verb', 'hook'), ('adjective', 'gay')],
    '8': [('noun', 'hoof'), ('verb', 'view'), ('adjective', 'heavy')],
    '9': [('noun', 'pie'), ('verb', 'buy'), ('adjective', 'happy')],
    # Two-digit mappings (subset for brevity, prioritizing nouns)
    '00': [('noun', 'sauce'), ('verb', 'assess'), ('adjective', 'sissy')],
    '01': [('noun', 'seed'), ('verb', 'swat'), ('adjective', 'sad')],
    '02': [('noun', 'sun'), ('verb', 'assign'), ('adjective', 'snowy')],
    '03': [('noun', 'sumo'), ('verb', 'assume'), ('adjective', 'awesome')],
    '04': [('noun', 'sierra'), ('verb', 'sorrow'), ('adjective', 'sorry')],
    '05': [('noun', 'soil'), ('verb', 'sell'), ('adjective', 'slow')],
    '06': [('noun', 'sewage'), ('verb', 'switch'), ('adjective', 'swishy')],
    '07': [('noun', 'sky'), ('verb', 'soak'), ('adjective', 'sick')],
    '08': [('noun', 'sofa'), ('verb', 'save'), ('adjective', 'savvy')],
    '09': [('noun', 'soap'), ('verb', 'sob'), ('adjective', 'sappy')],
    '10': [('noun', 'daisy'), ('verb', 'tease'), ('adjective', 'dizzy')],
    '11': [('noun', 'tattoo'), ('verb', 'edit'), ('adjective', 'tight')],
    '12': [('noun', 'tuna'), ('verb', 'widen'), ('adjective', 'wooden')],
    '13': [('noun', 'dome'), ('verb', 'time'), ('adjective', 'tame')],
    '14': [('noun', 'diary'), ('verb', 'draw'), ('adjective', 'dry')],
    '15': [('noun', 'tail'), ('verb', 'tell'), ('adjective', 'tall')],
    '16': [('noun', 'dish'), ('verb', 'teach'), ('adjective', 'whitish')],
    '17': [('noun', 'dog'), ('verb', 'take'), ('adjective', 'thick')],
    '18': [('noun', 'dove'), ('verb', 'defy'), ('adjective', 'deaf')],
    '19': [('noun', 'tuba'), ('verb', 'type'), ('adjective', 'deep')],
    '20': [('noun', 'nose'), ('verb', 'ionize'), ('adjective', 'noisy')],
    '21': [('noun', 'net'), ('verb', 'unite'), ('adjective', 'neat')],
    '22': [('noun', 'onion'), ('verb', 'nanny'), ('adjective', 'neon')],
    '23': [('noun', 'enemy'), ('verb', 'name'), ('adjective', 'numb')],
    '24': [('noun', 'winery'), ('verb', 'honour'), ('adjective', 'narrow')],
    '25': [('noun', 'nail'), ('verb', 'inhale'), ('adjective', 'annual')],
    '26': [('noun', 'nacho'), ('verb', 'enjoy'), ('adjective', 'nudgy')],
    '27': [('noun', 'neck'), ('verb', 'knock'), ('adjective', 'naggy')],
    '28': [('noun', 'knife'), ('verb', 'envy'), ('adjective', 'naïve')],
    '29': [('noun', 'honeybee'), ('verb', 'nab'), ('adjective', 'wannabe')],
    '30': [('noun', 'mouse'), ('verb', 'amuse'), ('adjective', 'messy')],
    '31': [('noun', 'meadow'), ('verb', 'meet'), ('adjective', 'mute')],
    '32': [('noun', 'moon'), ('verb', 'mine'), ('adjective', 'mean')],
    '33': [('noun', 'mummy'), ('verb', 'mime'), ('adjective', 'mum')],
    '34': [('noun', 'emery'), ('verb', 'marry'), ('adjective', 'merry')],
    '35': [('noun', 'mole'), ('verb', 'mail'), ('adjective', 'male')],
    '36': [('noun', 'match'), ('verb', 'mash'), ('adjective', 'mushy')],
    '37': [('noun', 'mug'), ('verb', 'mock'), ('adjective', 'mucky')],
    '38': [('noun', 'movie'), ('verb', 'move'), ('adjective', 'mauve')],
    '39': [('noun', 'map'), ('verb', 'mop'), ('adjective', 'wimpy')],
    '40': [('noun', 'rice'), ('verb', 'erase'), ('adjective', 'rosy')],
    '41': [('noun', 'road'), ('verb', 'read'), ('adjective', 'ready')],
    '42': [('noun', 'rain'), ('verb', 'ruin'), ('adjective', 'runny')],
    '43': [('noun', 'rum'), ('verb', 'ram'), ('adjective', 'haram')],
    '44': [('noun', 'aurora'), ('verb', 'rear'), ('adjective', 'rare')],
    '45': [('noun', 'railway'), ('verb', 'rule'), ('adjective', 'royal')],
    '46': [('noun', 'roach'), ('verb', 'reach'), ('adjective', 'rich')],
    '47': [('noun', 'rag'), ('verb', 'rake'), ('adjective', 'rocky')],
    '48': [('noun', 'roof'), ('verb', 'arrive'), ('adjective', 'rough')],
    '49': [('noun', 'rope'), ('verb', 'wrap'), ('adjective', 'ripe')],
    '50': [('noun', 'louse'), ('verb', 'lose'), ('adjective', 'lazy')],
    '51': [('noun', 'lady'), ('verb', 'let'), ('adjective', 'elite')],
    '52': [('noun', 'lion'), ('verb', 'align'), ('adjective', 'alien')],
    '53': [('noun', 'lime'), ('verb', 'loom'), ('adjective', 'lame')],
    '54': [('noun', 'lorry'), ('verb', 'lure'), ('adjective', 'leery')],
    '55': [('noun', 'lily'), ('verb', 'lull'), ('adjective', 'loyal')],
    '56': [('noun', 'leech'), ('verb', 'latch'), ('adjective', 'lush')],
    '57': [('noun', 'leg'), ('verb', 'lick'), ('adjective', 'lucky')],
    '58': [('noun', 'lava'), ('verb', 'love'), ('adjective', 'leafy')],
    '59': [('noun', 'lip'), ('verb', 'help'), ('adjective', 'loopy')],
    '60': [('noun', 'cheese'), ('verb', 'chase'), ('adjective', 'choosy')],
    '61': [('noun', 'cheetah'), ('verb', 'cheat'), ('adjective', 'chatty')],
    '62': [('noun', 'chin'), ('verb', 'chain'), ('adjective', 'shiny')],
    '63': [('noun', 'gem'), ('verb', 'jam'), ('adjective', 'sham')],
    '64': [('noun', 'shrew'), ('verb', 'jury'), ('adjective', 'cherry')],
    '65': [('noun', 'chilli'), ('verb', 'chill'), ('adjective', 'jolly')],
    '66': [('noun', 'cha-cha'), ('verb', 'judge'), ('adjective', 'Jewish')],
    '67': [('noun', 'chick'), ('verb', 'check'), ('adjective', 'shaky')],
    '68': [('noun', 'chef'), ('verb', 'achieve'), ('adjective', 'chief')],
    '69': [('noun', 'jeep'), ('verb', 'chop'), ('adjective', 'cheap')],
    '70': [('noun', 'goose'), ('verb', 'kiss'), ('adjective', 'cosy')],
    '71': [('noun', 'cat'), ('verb', 'quote'), ('adjective', 'good')],
    '72': [('noun', 'coin'), ('verb', 'weaken'), ('adjective', 'keen')],
    '73': [('noun', 'game'), ('verb', 'comb'), ('adjective', 'gummy')],
    '74': [('noun', 'crow'), ('verb', 'carry'), ('adjective', 'grey')],
    '75': [('noun', 'clay'), ('verb', 'kill'), ('adjective', 'cool')],
    '76': [('noun', 'cage'), ('verb', 'coach'), ('adjective', 'catchy')],
    '77': [('noun', 'cake'), ('verb', 'cook'), ('adjective', 'quick')],
    '78': [('noun', 'cave'), ('verb', 'give'), ('adjective', 'goofy')],
    '79': [('noun', 'cube'), ('verb', 'copy'), ('adjective', 'agape')],
    '80': [('noun', 'vase'), ('verb', 'fuse'), ('adjective', 'fussy')],
    '81': [('noun', 'video'), ('verb', 'fight'), ('adjective', 'fat')],
    '82': [('noun', 'fan'), ('verb', 'fine'), ('adjective', 'funny')],
    '83': [('noun', 'ovum'), ('verb', 'fume'), ('adjective', 'foamy')],
    '84': [('noun', 'fairy'), ('verb', 'fry'), ('adjective', 'furry')],
    '85': [('noun', 'fool'), ('verb', 'fly'), ('adjective', 'foul')],
    '86': [('noun', 'veggie'), ('verb', 'fetch'), ('adjective', 'fishy')],
    '87': [('noun', 'fig'), ('verb', 'fake'), ('adjective', 'foggy')],
    '88': [('noun', 'fife'), ('verb', 'viva'), ('adjective', 'fave')],
    '89': [('noun', 'vibe'), ('verb', 'fob'), ('adjective', 'fab')],
    '90': [('noun', 'boss'), ('verb', 'oppose'), ('adjective', 'busy')],
    '91': [('noun', 'bead'), ('verb', 'bite'), ('adjective', 'bad')],
    '92': [('noun', 'pony'), ('verb', 'ban'), ('adjective', 'bony')],
    '93': [('noun', 'puma'), ('verb', 'bomb'), ('adjective', 'balmy')],
    '94': [('noun', 'berry'), ('verb', 'bury'), ('adjective', 'pro')],
    '95': [('noun', 'bell'), ('verb', 'peel'), ('adjective', 'blue')],
    '96': [('noun', 'pouch'), ('verb', 'patch'), ('adjective', 'bushy')],
    '97': [('noun', 'bike'), ('verb', 'poke'), ('adjective', 'back')],
    '98': [('noun', 'beef'), ('verb', 'pave'), ('adjective', 'puffy')],
    '99': [('noun', 'pipe'), ('verb', 'pop'), ('adjective', 'baby')]
}

def generate_mnemonic_phrase(number):
    """Generate a grammatically valid phrase for a given number using the Mnemonic Major System."""
    # Validate input
    try:
        num = int(number)
        if num < 0:
            raise ValueError("Number must be non-negative")
    except ValueError:
        return "Invalid input: Please provide a positive integer"

    # Convert number to string for processing
    num_str = str(num).lstrip('0') or '0'  # Handle leading zeros or zero input
    length = len(num_str)

    # Single-digit: return a random single word (prefer noun)
    if length == 1:
        words = word_dict[num_str]
        return random.choice([w[1] for w in words if w[0] == 'noun']) or random.choice([w[1] for w in words])

    # Two-digit: return a noun phrase (adjective + noun)
    if length == 2:
        words = word_dict[num_str]
        adj = random.choice([w[1] for w in word_dict[num_str[0]] if w[0] == 'adjective'])
        noun = random.choice([w[1] for w in words if w[0] == 'noun'])
        return f"{adj} {noun}"

    # Three-digit: return a simple sentence (noun verb noun)
    if length == 3:
        first = num_str[0]
        second = num_str[1]
        third = num_str[2]
        subject = random.choice([w[1] for w in word_dict[first] if w[0] == 'noun'])
        verb = random.choice([w[1] for w in word_dict[second] if w[0] == 'verb'])
        obj = random.choice([w[1] for w in word_dict[third] if w[0] == 'noun'])
        return f"{subject} {verb}s {obj}"  # Add 's' for verb agreement

    # Four or more digits: split into pairs, form a sentence (noun verb adjective noun)
    # If odd length, handle last digit separately
    words = []
    for i in range(0, length - (length % 2), 2):
        pair = num_str[i:i+2]
        word = random.choice([w[1] for w in word_dict[pair] if w[0] == 'noun'])
        words.append(word)
    if length % 2 == 1:
        last_digit = num_str[-1]
        word = random.choice([w[1] for w in word_dict[last_digit] if w[0] == 'noun'])
        words.append(word)

    # Construct sentence
    if len(words) == 2:
        adj = random.choice([w[1] for w in word_dict[num_str[0]] if w[0] == 'adjective'])
        verb = random.choice([w[1] for w in word_dict[num_str[1]] if w[0] == 'verb'])
        return f"{words[0]} {verb}s {adj} {words[1]}"
    else:
        # For longer numbers, join words into a compound phrase
        return " ".join(words)

# Command-line argument parsing
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate a mnemonic phrase for a number using the Mnemonic Major System")
    parser.add_argument("number", type=str, help="A positive integer to convert to a mnemonic phrase")
    args = parser.parse_args()
    
    print(f"Number {args.number}: {generate_mnemonic_phrase(args.number)}")