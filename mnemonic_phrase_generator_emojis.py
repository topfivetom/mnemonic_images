# Mnemonic Major System Phrase Generator with Image and Emoticon Table
# Converts numbers into grammatically valid phrases using the Mnemonic Major System
# Generates a table of words, their vivid image descriptions, and matching emoticons
# Accepts a number as a command-line argument

import random
import argparse
from tabulate import tabulate  # For table formatting; install via `pip install tabulate`

# Word dictionary based on Mnemonic Major System (from Wikipedia) with image descriptions and emoticons
word_dict = {
    # Single-digit mappings (type, word, image description, emoticon/character)
    '0': [('noun', 'sauce', 'a bottle of red ketchup squirting everywhere', '🥫'), ('verb', 'sew', 'a needle stitching a bright red thread', '🪡'), ('adjective', 'easy', 'a smooth, glowing path winding through a forest', '➡️')],
    '1': [('noun', 'hat', 'a tall black top hat bouncing on a stage', '🎩'), ('verb', 'hate', 'a red-faced person angrily stomping', '😣'), ('adjective', 'hot', 'a blazing campfire spitting sparks', '🔥')],
    '2': [('noun', 'hen', 'a clucking chicken pecking at golden corn', '🐔'), ('verb', 'know', 'a wise owl nodding with glowing eyes', '🦉'), ('adjective', 'new', 'a shiny, sparkling car fresh off the lot', '✨')],
    '3': [('noun', 'home', 'a cozy cabin with smoke curling from the chimney', '🏠'), ('verb', 'aim', 'an archer pulling a bow with a sharp arrow', '🏹'), ('adjective', 'yummy', 'a steaming chocolate cake dripping with icing', '🍰')],
    '4': [('noun', 'arrow', 'a flaming arrow soaring through the sky', '🏹'), ('verb', 'row', 'a rower paddling fiercely in a stormy river', '🚣'), ('adjective', 'hairy', 'a shaggy dog shaking off water', '🐶')],
    '5': [('noun', 'whale', 'a massive whale breaching with a splash', '🐳'), ('verb', 'heal', 'a glowing green bandage wrapping a wound', '🩹'), ('adjective', 'oily', 'a slick, shiny oil puddle reflecting rainbows', '🌈')],
    '6': [('noun', 'shoe', 'a shiny red high-heeled shoe tap-dancing', '👠'), ('verb', 'chew', 'a dog gnawing a juicy bone', '🦴'), ('adjective', 'itchy', 'a person scratching a red, bumpy rash', '🤔')],
    '7': [('noun', 'cow', 'a spotted cow munching green grass', '🐄'), ('verb', 'hook', 'a fishing hook snagging a wriggling fish', '🎣'), ('adjective', 'gay', 'a rainbow flag waving in a festive parade', '🏳️‍🌈')],
    '8': [('noun', 'hoof', 'a horse’s hoof kicking up dust on a trail', '🐎'), ('verb', 'view', 'a telescope peering at twinkling stars', '🔭'), ('adjective', 'heavy', 'a massive boulder rolling down a hill', '🪨')],
    '9': [('noun', 'pie', 'a steaming apple pie with a golden crust', '🥧'), ('verb', 'buy', 'a hand grabbing a shiny gold coin', '💰'), ('adjective', 'happy', 'a child laughing with colorful balloons', '🎈')],
    # Two-digit mappings (type, word, image description, emoticon/character)
    '00': [('noun', 'sauce', 'a bottle of red ketchup squirting everywhere', '🥫'), ('verb', 'assess', 'a judge with a clipboard inspecting a car', '📋'), ('adjective', 'sissy', 'a frilly pink dress fluttering in the wind', '👗')],
    '01': [('noun', 'seed', 'a sunflower seed sprouting in rich soil', '🌱'), ('verb', 'swat', 'a flyswatter smacking a buzzing fly', '🪰'), ('adjective', 'sad', 'a drooping willow tree in the rain', '😢')],
    '02': [('noun', 'sun', 'a blazing sun radiating golden light', '☀️'), ('verb', 'assign', 'a teacher handing out bright red folders', '📁'), ('adjective', 'snowy', 'a snow-covered mountain sparkling under moonlight', '❄️')],
    '03': [('noun', 'sumo', 'a massive sumo wrestler stomping the ring', '🤼'), ('verb', 'assume', 'a detective squinting at a glowing clue', '🔍'), ('adjective', 'awesome', 'a fireworks display exploding in vibrant colors', '🎆')],
    '04': [('noun', 'sierra', 'jagged mountain peaks under a starry sky', '🏔️'), ('verb', 'sorrow', 'a person weeping by a dark, misty lake', '😢'), ('adjective', 'sorry', 'a puppy with droopy ears looking guilty', '🐶')],
    '05': [('noun', 'soil', 'rich brown soil teeming with worms', '🌍'), ('verb', 'sell', 'a market stall with colorful fruits', '🍎'), ('adjective', 'slow', 'a lazy turtle crawling across a sunny field', '🐢')],
    '06': [('noun', 'sewage', 'a bubbling green sewer pipe leaking', '💧'), ('verb', 'switch', 'a hand flipping a glowing light switch', '💡'), ('adjective', 'swishy', 'a silky dress swaying in the breeze', '👗')],
    '07': [('noun', 'sky', 'a vibrant blue sky with fluffy white clouds', '☁️'), ('verb', 'soak', 'a sponge dripping with soapy water', '🧽'), ('adjective', 'sick', 'a green-faced person clutching their stomach', '🤢')],
    '08': [('noun', 'sofa', 'a plush red sofa with soft cushions', '🛋️'), ('verb', 'save', 'a superhero rescuing a kitten from a tree', '🦸'), ('adjective', 'savvy', 'a sharp-dressed spy with a sly grin', '😎')],
    '09': [('noun', 'soap', 'a bubbly bar of soap slipping in a tub', '🧼'), ('verb', 'sob', 'a person crying rivers of tears', '😭'), ('adjective', 'sappy', 'a sticky maple tree dripping syrup', '🌳')],
    '10': [('noun', 'daisy', 'a bright white daisy swaying in a meadow', '🌼'), ('verb', 'tease', 'a child sticking out their tongue playfully', '😜'), ('adjective', 'dizzy', 'a spinning top wobbling wildly', '🎡')],
    '11': [('noun', 'tattoo', 'a colorful dragon tattoo glowing on skin', '🐉'), ('verb', 'edit', 'a red pen marking up a manuscript', '✍️'), ('adjective', 'tight', 'a coiled spring ready to bounce', '🪢')],
    '12': [('noun', 'tuna', 'a silver tuna fish leaping from the ocean', '🐟'), ('verb', 'widen', 'a river expanding into a roaring waterfall', '🌊'), ('adjective', 'wooden', 'a carved wooden statue standing tall', '🪵')],
    '13': [('noun', 'dome', 'a golden dome gleaming under the sun', '🏛️'), ('verb', 'time', 'a ticking grandfather clock with a swinging pendulum', '🕰️'), ('adjective', 'tame', 'a gentle lion nuzzling a trainer', '🦁')],
    '14': [('noun', 'diary', 'a leather-bound diary with a glowing pen', '📓'), ('verb', 'draw', 'an artist sketching a vibrant sunset', '🎨'), ('adjective', 'dry', 'a cracked desert floor under a scorching sun', '🏜️')],
    '15': [('noun', 'tail', 'a fluffy fox tail swishing in the wind', '🦊'), ('verb', 'tell', 'a storyteller gesturing by a campfire', '🔥'), ('adjective', 'tall', 'a towering skyscraper piercing the clouds', '🏙️')],
    '16': [('noun', 'dish', 'a shiny porcelain dish stacked with cookies', '🍪'), ('verb', 'teach', 'a chalkboard with colorful equations', '📚'), ('adjective', 'whitish', 'a glowing white pearl in an oyster', '🦪')],
    '17': [('noun', 'dog', 'a playful dog chasing its tail', '🐶'), ('verb', 'take', 'a hand grabbing a shiny apple', '🍎'), ('adjective', 'thick', 'a dense forest of towering trees', '🌲')],
    '18': [('noun', 'dove', 'a white dove soaring with an olive branch', '🕊️'), ('verb', 'defy', 'a rebel climbing a steep cliff', '🧗'), ('adjective', 'deaf', 'a silent night under twinkling stars', '🌟')],
    '19': [('noun', 'tuba', 'a golden tuba blasting loud notes', '🎺'), ('verb', 'type', 'a typewriter clacking with flying keys', '⌨️'), ('adjective', 'deep', 'a dark, endless ocean abyss', '🌊')],
    '20': [('noun', 'nose', 'a twitching nose sniffing a flower', '👃'), ('verb', 'ionize', 'a glowing plasma ball sparking', '⚡️'), ('adjective', 'noisy', 'a bustling market with shouting vendors', '📣')],
    '21': [('noun', 'net', 'a fishing net hauling colorful fish', '🎣'), ('verb', 'unite', 'hands joining in a circle of unity', '🤝'), ('adjective', 'neat', 'a perfectly organized desk with pens', '🖌️')],
    '22': [('noun', 'onion', 'a pungent onion making eyes water', '🧅'), ('verb', 'nanny', 'a nanny pushing a stroller in a park', '🍼'), ('adjective', 'neon', 'a glowing neon sign flashing bright', '💡')],
    '23': [('noun', 'enemy', 'a shadowy figure lurking in an alley', '🕵️'), ('verb', 'name', 'a name tag pinned on a bright shirt', '🏷️'), ('adjective', 'numb', 'a frozen hand in icy snow', '❄️')],
    '24': [('noun', 'winery', 'rows of grapevines under a sunset', '🍇'), ('verb', 'honour', 'a knight bowing with a shining sword', '⚔️'), ('adjective', 'narrow', 'a tight rope bridge over a canyon', '🌉')],
    '25': [('noun', 'nail', 'a rusty nail hammered into wood', '🔨'), ('verb', 'inhale', 'a deep breath in a misty forest', '🌬️'), ('adjective', 'annual', 'a calendar flipping to a new year', '📅')],
    '26': [('noun', 'nacho', 'a cheesy nacho dripping with salsa', '🌮'), ('verb', 'enjoy', 'a person savoring a juicy burger', '🍔'), ('adjective', 'nudgy', 'a pesky fly buzzing around a picnic', '🪰')],
    '27': [('noun', 'neck', 'a giraffe’s long neck stretching for leaves', '🦒'), ('verb', 'knock', 'a fist pounding on a wooden door', '🚪'), ('adjective', 'naggy', 'a scolding teacher waving a ruler', '📏')],
    '28': [('noun', 'knife', 'a sharp knife slicing a ripe tomato', '🔪'), ('verb', 'envy', 'a green-eyed cat staring at a bird', '😾'), ('adjective', 'naïve', 'a wide-eyed child with a big lollipop', '🍭')],
    '29': [('noun', 'honeybee', 'a buzzing bee landing on a flower', '🐝'), ('verb', 'nab', 'a thief snatching a sparkling jewel', '💎'), ('adjective', 'wannabe', 'a kid in a superhero cape jumping', '🦸')],
    '30': [('noun', 'mouse', 'a tiny mouse nibbling on cheese', '🐭'), ('verb', 'amuse', 'a clown juggling colorful balls', '🤡'), ('adjective', 'messy', 'a room scattered with toys', '🎲')],
    '31': [('noun', 'meadow', 'a green meadow with wildflowers', '🌾'), ('verb', 'meet', 'two friends hugging under a tree', '🤗'), ('adjective', 'mute', 'a silent mime with a white face', '🎭')],
    '32': [('noun', 'moon', 'a glowing full moon in a starry sky', '🌕'), ('verb', 'mine', 'a miner digging with a shiny pickaxe', '⛏️'), ('adjective', 'mean', 'a bully sneering with crossed arms', '😣')],
    '33': [('noun', 'mummy', 'a wrapped mummy shuffling in a tomb', '🪦'), ('verb', 'mime', 'a mime trapped in an invisible box', '🎭'), ('adjective', 'mum', 'a finger to lips in a quiet library', '🤫')],
    '34': [('noun', 'emery', 'an emery board filing a shiny nail', '💅'), ('verb', 'marry', 'a couple exchanging rings at a wedding', '💍'), ('adjective', 'merry', 'a festive Santa with a sack of gifts', '🎅')],
    '35': [('noun', 'mole', 'a mole popping out of a dirt mound', '🕳️'), ('verb', 'mail', 'a red mailbox stuffed with letters', '📬'), ('adjective', 'male', 'a rooster crowing at dawn', '🐓')],
    '36': [('noun', 'match', 'a lit match flaring with a bright flame', '🔥'), ('verb', 'mash', 'a potato masher squashing spuds', '🥔'), ('adjective', 'mushy', 'a soggy sandwich dripping sauce', '🥪')],
    '37': [('noun', 'mug', 'a steaming coffee mug on a cozy table', '☕'), ('verb', 'mock', 'a parrot mimicking a loud laugh', '🦜'), ('adjective', 'mucky', 'a pig rolling in sticky mud', '🐖')],
    '38': [('noun', 'movie', 'a glowing movie screen with popcorn', '🎬'), ('verb', 'move', 'a truck hauling a heavy load', '🚚'), ('adjective', 'mauve', 'a mauve scarf fluttering in the wind', '🧣')],
    '39': [('noun', 'map', 'an old treasure map with a red X', '🗺️'), ('verb', 'mop', 'a mop cleaning a shiny floor', '🧹'), ('adjective', 'wimpy', 'a small plant wilting in the heat', '🌱')],
    '40': [('noun', 'rice', 'a bowl of steaming white rice', '🍚'), ('verb', 'erase', 'an eraser wiping a chalkboard clean', '🧽'), ('adjective', 'rosy', 'a rosy cheek blushing in the cold', '😊')],
    '41': [('noun', 'road', 'a winding road through green hills', '🛤️'), ('verb', 'read', 'a child reading a colorful book', '📖'), ('adjective', 'ready', 'a runner poised at the starting line', '🏃')],
    '42': [('noun', 'rain', 'raindrops splashing on a bright umbrella', '☔'), ('verb', 'ruin', 'a castle crumbling into dust', '🏰'), ('adjective', 'runny', 'a melting ice cream cone dripping', '🍦')],
    '43': [('noun', 'rum', 'a pirate’s rum bottle on a sandy beach', '🍹'), ('verb', 'ram', 'a goat ramming a wooden fence', '🐐'), ('adjective', 'haram', 'a forbidden sign glowing red', '🚫')],
    '44': [('noun', 'aurora', 'a shimmering aurora lighting the night sky', '🌌'), ('verb', 'rear', 'a horse rearing on its hind legs', '🐎'), ('adjective', 'rare', 'a sparkling diamond in a velvet box', '💎')],
    '45': [('noun', 'railway', 'a steam train chugging on tracks', '🚂'), ('verb', 'rule', 'a king with a golden crown commanding', '👑'), ('adjective', 'royal', 'a purple velvet cape flowing', '🧙')],
    '46': [('noun', 'roach', 'a scurrying cockroach in a dark corner', '🪳'), ('verb', 'reach', 'an arm stretching for a shiny apple', '🍎'), ('adjective', 'rich', 'a pile of glittering gold coins', '💰')],
    '47': [('noun', 'rag', 'a tattered rag flapping in the wind', '🧵'), ('verb', 'rake', 'a rake gathering a pile of autumn leaves', '🍂'), ('adjective', 'rocky', 'a jagged rock cliff under a stormy sky', '⛰️')],
    '48': [('noun', 'roof', 'a red-tiled roof under a sunny sky', '🏠'), ('verb', 'arrive', 'a plane landing on a bright runway', '✈️'), ('adjective', 'rough', 'a stormy sea with crashing waves', '🌊')],
    '49': [('noun', 'rope', 'a coiled rope swinging from a tree', '🪢'), ('verb', 'wrap', 'a gift wrapped in shiny red paper', '🎁'), ('adjective', 'ripe', 'a juicy red apple ready to pick', '🍎')],
    '50': [('noun', 'louse', 'a tiny louse crawling on a leaf', '🪲'), ('verb', 'lose', 'a dropped coin rolling away', '💸'), ('adjective', 'lazy', 'a cat napping in a sunny spot', '😺')],
    '51': [('noun', 'lady', 'a lady in a flowing red dress', '👩'), ('verb', 'let', 'a gate opening to a green field', '🚪'), ('adjective', 'elite', 'a gold medal shining on a podium', '🏅')],
    '52': [('noun', 'lion', 'a roaring lion with a golden mane', '🦁'), ('verb', 'align', 'a ruler straightening a stack of books', '📚'), ('adjective', 'alien', 'a glowing green UFO hovering', '👽')],
    '53': [('noun', 'lime', 'a juicy lime squirting green juice', '🍋'), ('verb', 'loom', 'a weaving loom with colorful threads', '🧵'), ('adjective', 'lame', 'a limping horse on a dusty trail', '🐎')],
    '54': [('noun', 'lorry', 'a red lorry hauling heavy cargo', '🚚'), ('verb', 'lure', 'a shiny lure bobbing in the water', '🎣'), ('adjective', 'leery', 'a suspicious eye peering through a keyhole', '👁️')],
    '55': [('noun', 'lily', 'a white lily blooming in a pond', '🌸'), ('verb', 'lull', 'a baby rocking in a gentle cradle', '🍼'), ('adjective', 'loyal', 'a dog sitting faithfully by its owner', '🐶')],
    '56': [('noun', 'leech', 'a slimy leech clinging to a rock', '🪱'), ('verb', 'latch', 'a rusty latch locking a wooden gate', '🔒'), ('adjective', 'lush', 'a vibrant jungle with dripping vines', '🌿')],
    '57': [('noun', 'leg', 'a strong leg kicking a soccer ball', '⚽'), ('verb', 'lick', 'a tongue licking a swirly lollipop', '🍭'), ('adjective', 'lucky', 'a four-leaf clover glowing green', '🍀')],
    '58': [('noun', 'lava', 'red-hot lava flowing down a volcano', '🌋'), ('verb', 'love', 'a heart-shaped balloon floating high', '❤️'), ('adjective', 'leafy', 'a tree with fluttering green leaves', '🌳')],
    '59': [('noun', 'lip', 'bright red lips smiling widely', '💋'), ('verb', 'help', 'a hand lifting a heavy box', '📦'), ('adjective', 'loopy', 'a rollercoaster looping wildly', '🎢')],
    '60': [('noun', 'cheese', 'a wedge of yellow cheese on a plate', '🧀'), ('verb', 'chase', 'a cat chasing a laser dot', '😺'), ('adjective', 'choosy', 'a picky shopper examining apples', '🍎')],
    '61': [('noun', 'cheetah', 'a cheetah sprinting across a savanna', '🐆'), ('verb', 'cheat', 'a card player hiding an ace', '🃏'), ('adjective', 'chatty', 'a parrot squawking loudly', '🦜')],
    '62': [('noun', 'chin', 'a strong chin with a superhero jawline', '😎'), ('verb', 'chain', 'a heavy chain locking a gate', '🔗'), ('adjective', 'shiny', 'a polished diamond sparkling bright', '💎')],
    '63': [('noun', 'gem', 'a glittering ruby in a velvet box', '💎'), ('verb', 'jam', 'a jar of sticky strawberry jam', '🍓'), ('adjective', 'sham', 'a fake gold coin glinting falsely', '💸')],
    '64': [('noun', 'shrew', 'a tiny shrew scurrying through grass', '🐀'), ('verb', 'jury', 'a jury box with stern faces', '⚖️'), ('adjective', 'cherry', 'a bright red cherry on a sundae', '🍒')],
    '65': [('noun', 'chilli', 'a fiery red chilli sparking flames', '🌶️'), ('verb', 'chill', 'a person relaxing in a hammock', '🏖️'), ('adjective', 'jolly', 'a laughing Santa with a red hat', '🎅')],
    '66': [('noun', 'cha-cha', 'a couple dancing the cha-cha in sparkly outfits', '💃'), ('verb', 'judge', 'a gavel banging in a courtroom', '⚖️'), ('adjective', 'Jewish', 'a menorah glowing with candles', '🕎')],
    '67': [('noun', 'chick', 'a fluffy yellow chick cheeping', '🐤'), ('verb', 'check', 'a clipboard with a checked list', '✅'), ('adjective', 'shaky', 'a wobbling tower of blocks', '🪁')],
    '68': [('noun', 'chef', 'a chef tossing a pizza in the air', '🍕'), ('verb', 'achieve', 'a trophy lifted in victory', '🏆'), ('adjective', 'chief', 'a chief’s headdress with bright feathers', '🪶')],
    '69': [('noun', 'jeep', 'a rugged jeep bouncing on a dirt road', '🚙'), ('verb', 'chop', 'an axe chopping a log in half', '🪓'), ('adjective', 'cheap', 'a stack of discounted price tags', '🏷️')],
    '70': [('noun', 'goose', 'a honking goose flapping its wings', '🦢'), ('verb', 'kiss', 'a red lipstick mark on a cheek', '💋'), ('adjective', 'cosy', 'a warm blanket by a fireplace', '🔥')],
    '71': [('noun', 'cat', 'a purring cat curled in a sunny spot', '😺'), ('verb', 'quote', 'a speech bubble with famous words', '💬'), ('adjective', 'good', 'a thumbs-up with a big smile', '👍')],
    '72': [('noun', 'coin', 'a shiny gold coin spinning', '🪙'), ('verb', 'weaken', 'a crumbling wall falling apart', '🪨'), ('adjective', 'keen', 'a sharp eye scanning a horizon', '👁️')],
    '73': [('noun', 'game', 'a chessboard with a winning move', '♟️'), ('verb', 'comb', 'a comb smoothing long hair', '💇'), ('adjective', 'gummy', 'a sticky gummy bear bouncing', '🍬')],
    '74': [('noun', 'crow', 'a black crow cawing on a branch', '🐦'), ('verb', 'carry', 'a stork carrying a bundle in its beak', '🦩'), ('adjective', 'grey', 'a grey cloud drifting in the sky', '☁️')],
    '75': [('noun', 'clay', 'a clay pot spinning on a wheel', '🏺'), ('verb', 'kill', 'a sword slashing through a target', '⚔️'), ('adjective', 'cool', 'a pair of sunglasses on ice', '🕶️')],
    '76': [('noun', 'cage', 'a golden birdcage with a singing bird', '🐦'), ('verb', 'coach', 'a coach blowing a whistle on a field', '🏟️'), ('adjective', 'catchy', 'a jingle note bouncing in the air', '🎶')],
    '77': [('noun', 'cake', 'a layered cake with dripping frosting', '🎂'), ('verb', 'cook', 'a pot simmering with steaming soup', '🍲'), ('adjective', 'quick', 'a lightning bolt flashing across the sky', '⚡️')],
    '78': [('noun', 'cave', 'a dark cave with glowing stalactites', '🪨'), ('verb', 'give', 'a hand offering a shiny gift', '🎁'), ('adjective', 'goofy', 'a clown with a red nose honking', '🤡')],
    '79': [('noun', 'cube', 'a glowing Rubik’s cube spinning', '🟦'), ('verb', 'copy', 'a photocopier spitting out papers', '📄'), ('adjective', 'agape', 'a wide-open mouth in amazement', '😲')],
    '80': [('noun', 'vase', 'a delicate vase with bright roses', '🏺'), ('verb', 'fuse', 'a sparking fuse burning fast', '💥'), ('adjective', 'fussy', 'a picky eater pushing peas away', '🥗')],
    '81': [('noun', 'video', 'a glowing TV screen playing a movie', '📺'), ('verb', 'fight', 'two boxers sparring in a ring', '🥊'), ('adjective', 'fat', 'a plump pig rolling in mud', '🐖')],
    '82': [('noun', 'fan', 'a spinning ceiling fan blowing air', '🌀'), ('verb', 'fine', 'a judge’s gavel setting a fine', '⚖️'), ('adjective', 'funny', 'a comedian with a microphone laughing', '😂')],
    '83': [('noun', 'ovum', 'a glowing egg in a nest', '🥚'), ('verb', 'fume', 'a smoky chimney puffing clouds', '💨'), ('adjective', 'foamy', 'a frothy wave crashing on a beach', '🌊')],
    '84': [('noun', 'fairy', 'a fairy sprinkling glittery dust', '🧚'), ('verb', 'fry', 'a sizzling pan with frying eggs', '🍳'), ('adjective', 'furry', 'a fluffy bunny hopping in grass', '🐰')],
    '85': [('noun', 'fool', 'a jester juggling colorful balls', '🤡'), ('verb', 'fly', 'a bird soaring with spread wings', '🐦'), ('adjective', 'foul', 'a smelly skunk spraying mist', '🦨')],
    '86': [('noun', 'veggie', 'a pile of colorful carrots and peas', '🥕'), ('verb', 'fetch', 'a dog retrieving a bright red ball', '🎾'), ('adjective', 'fishy', 'a fishy smell from a dock', '🐟')],
    '87': [('noun', 'fig', 'a ripe fig bursting with juice', '🍇'), ('verb', 'fake', 'a magician pulling a rabbit from a hat', '🎩'), ('adjective', 'foggy', 'a misty forest with dim light', '🌫️')],
    '88': [('noun', 'fife', 'a fife player in a marching band', '🎶'), ('verb', 'viva', 'a cheering crowd waving flags', '🎉'), ('adjective', 'fave', 'a heart marking a favorite book', '❤️')],
    '89': [('noun', 'vibe', 'a groovy vibe with pulsing music', '🎵'), ('verb', 'fob', 'a key fob unlocking a shiny car', '🔑'), ('adjective', 'fab', 'a dazzling dress sparkling on stage', '✨')],
    '90': [('noun', 'boss', 'a boss in a suit shouting orders', '💼'), ('verb', 'oppose', 'two debaters arguing fiercely', '🗣️'), ('adjective', 'busy', 'a buzzing office with ringing phones', '📞')],
    '91': [('noun', 'bead', 'a shiny bead on a colorful necklace', '📿'), ('verb', 'bite', 'a dog biting a juicy bone', '🦴'), ('adjective', 'bad', 'a stormy cloud with lightning', '⛈️')],
    '92': [('noun', 'pony', 'a pony galloping in a green field', '🐎'), ('verb', 'ban', 'a red stop sign blocking a path', '🚫'), ('adjective', 'bony', 'a skeleton rattling in a closet', '💀')],
    '93': [('noun', 'puma', 'a sleek puma stalking in the jungle', '🐆'), ('verb', 'bomb', 'a cartoon bomb with a lit fuse', '💣'), ('adjective', 'balmy', 'a warm breeze through palm trees', '🌴')],
    '94': [('noun', 'berry', 'a juicy red berry on a bush', '🍓'), ('verb', 'bury', 'a shovel digging a deep hole', '⛏️'), ('adjective', 'pro', 'a gold trophy for a champion', '🏆')],
    '95': [('noun', 'bell', 'a shiny bell ringing loudly', '🔔'), ('verb', 'peel', 'a hand peeling a bright orange', '🍊'), ('adjective', 'blue', 'a deep blue ocean under the sun', '🌊')],
    '96': [('noun', 'pouch', 'a kangaroo pouch with a joey peeking', '🦘'), ('verb', 'patch', 'a needle sewing a colorful patch', '🪡'), ('adjective', 'bushy', 'a squirrel’s bushy tail flicking', '🐿️')],
    '97': [('noun', 'bike', 'a red bike speeding down a hill', '🚲'), ('verb', 'poke', 'a finger poking a soft balloon', '🎈'), ('adjective', 'back', 'a backpack stuffed with gear', '🎒')],
    '98': [('noun', 'beef', 'a sizzling steak on a grill', '🥩'), ('verb', 'pave', 'a steamroller paving a smooth road', '🚜'), ('adjective', 'puffy', 'a puffy cloud floating high', '☁️')],
    '99': [('noun', 'pipe', 'a rusty pipe leaking water', '🚰'), ('verb', 'pop', 'a balloon popping with a loud bang', '🎈'), ('adjective', 'baby', 'a giggling baby with a tiny rattle', '🍼')]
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
    parser = argparse.ArgumentParser(description="Generate a mnemonic phrase with image descriptions and emoticons using the Mnemonic Major System")
    parser.add_argument("number", type=str, help="A positive integer to convert to a mnemonic phrase")
    args = parser.parse_args()
    
    phrase = generate_mnemonic_phrase(args.number)
    if phrase.startswith("Invalid"):
        print(phrase)
    else:
        print(f"Number {args.number}: {phrase}")
        # Generate table of words, images, and emoticons
        words = phrase.split()
        table_data = []
        for word in words:
            # Find the word in the dictionary to get its image and emoticon
            for key, entries in word_dict.items():
                for entry in entries:
                    if entry[1] == word:
                        table_data.append([word, entry[2], entry[3]])
                        break
        headers = ["Word", "Image Description", "Emoticon/Character"]
        print(tabulate(table_data, headers=headers, tablefmt="grid"))
        # Fallback formatted string table (if tabulate is unavailable):
        # print(f"{'Word':<15} {'Image Description':<50} {'Emoticon/Character':<15}")
        # print("-" * 80)
        # for row in table_data:
        #     print(f"{row[0]:<15} {row[1]:<50} {row[2]:<15}")