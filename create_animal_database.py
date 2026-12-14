import json
from pathlib import Path
from transformers import AutoConfig
ANIMALS = [
    ("African elephant", "Loxodonta africana", "African elephant, Loxodonta africana"),
    ("Asian elephant", "Elephas maximus", "Indian elephant, Elephas maximus"),
    ("Lion", "Panthera leo", "lion, king of beasts, Panthera leo"),
    ("Tiger", "Panthera tigris", "tiger, Panthera tigris"),
    ("Leopard", "Panthera pardus", "leopard, Panthera pardus"),
    ("Snow leopard", "Panthera uncia", "snow leopard, ounce, Panthera uncia"),
    ("Cheetah", "Acinonyx jubatus", None),
    ("Jaguar", "Panthera onca", None),
    ("Cougar", "Puma concolor", "cougar, puma, catamount, mountain lion, painter, panther, Felis concolor"),
    ("Red fox", "Vulpes vulpes", "red fox, Vulpes vulpes"),
    ("Arctic fox", "Vulpes lagopus", "Arctic fox, white fox, Alopex lagopus"),
    ("Gray wolf", "Canis lupus", "timber wolf, grey wolf, gray wolf, Canis lupus"),
    ("Coyote", "Canis latrans", "coyote, prairie wolf, brush wolf, Canis latrans"),
    ("African wild dog", "Lycaon pictus", "African hunting dog, hyena dog, Cape hunting dog, Lycaon pictus"),
    ("Brown bear", "Ursus arctos", "brown bear, bruin, Ursus arctos"),
    ("American black bear", "Ursus americanus", "American black bear, black bear, Ursus americanus, Euarctos americanus"),
    ("Polar bear", "Ursus maritimus", "ice bear, polar bear, Ursus Maritimus, Thalarctos maritimus"),
    ("Giant panda", "Ailuropoda melanoleuca", "giant panda, panda, panda bear, coon bear, Ailuropoda melanoleuca"),
    ("Red panda", "Ailurus fulgens", "lesser panda, red panda, panda, bear cat, cat bear, Ailurus fulgens"),
    ("Raccoon", "Procyon lotor", None),
    ("Meerkat", "Suricata suricatta", None),
    ("Sea otter", "Enhydra lutris", None),
    ("North American river otter", "Lontra canadensis", "otter"),
    ("Giant otter", "Pteronura brasiliensis", None),
    ("Harbor seal", "Phoca vitulina", None),
    ("California sea lion", "Zalophus californianus", "sea lion"),
    ("Walrus", "Odobenus rosmarus", None),
    ("Gray whale", "Eschrichtius robustus", "grey whale, gray whale, devilfish, Eschrichtius gibbosus, Eschrichtius robustus"),
    ("Blue whale", "Balaenoptera musculus", None),
    ("Humpback whale", "Megaptera novaeangliae", None),
    ("Killer whale", "Orcinus orca", "killer whale, killer, orca, grampus, sea wolf, Orcinus orca"),
    ("Narwhal", "Monodon monoceros", None),
    ("Beluga whale", "Delphinapterus leucas", None),
    ("Bottlenose dolphin", "Tursiops truncatus", None),
    ("Sperm whale", "Physeter macrocephalus", None),
    ("Giraffe", "Giraffa camelopardalis", None),
    ("Plains zebra", "Equus quagga", "zebra"),
    ("Hippopotamus", "Hippopotamus amphibius", "hippopotamus, hippo, river horse, Hippopotamus amphibius"),
    ("White rhinoceros", "Ceratotherium simum", None),
    ("Bactrian camel", "Camelus bactrianus", None),
    ("Dromedary camel", "Camelus dromedarius", "Arabian camel, dromedary, Camelus dromedarius"),
    ("Red kangaroo", "Osphranter rufus", None),
    ("Agile wallaby", "Notamacropus agilis", "wallaby, brush kangaroo"),
    ("Koala", "Phascolarctos cinereus", "koala, koala bear, kangaroo bear, native bear, Phascolarctos cinereus"),
    ("Three-toed sloth", "Bradypus tridactylus", "three-toed sloth, ai, Bradypus tridactylus"),
    ("Platypus", "Ornithorhynchus anatinus", "platypus, duckbill, duckbilled platypus, duck-billed platypus"),
    ("Chimpanzee", "Pan troglodytes", "chimpanzee, chimp, Pan troglodytes"),
    ("Western gorilla", "Gorilla gorilla", "gorilla, Gorilla gorilla"),
    ("Bornean orangutan", "Pongo pygmaeus", "orangutan, orang, orangutang, Pongo pygmaeus"),
    ("Ring-tailed lemur", "Lemur catta", "Madagascar cat, ring-tailed lemur, Lemur catta"),
    ("Capybara", "Hydrochoerus hydrochaeris", None),
    ("Red squirrel", "Sciurus vulgaris", None),
    ("Fox squirrel", "Sciurus niger", "fox squirrel, eastern fox squirrel, Sciurus niger"),
    ("European hedgehog", "Erinaceus europaeus", None),
    ("Nine-banded armadillo", "Dasypus novemcinctus", None),
    ("Bald eagle", "Haliaeetus leucocephalus", "bald eagle, American eagle, Haliaeetus leucocephalus"),
    ("Golden eagle", "Aquila chrysaetos", None),
    ("Peregrine falcon", "Falco peregrinus", None),
    ("Great horned owl", "Bubo virginianus", None),
    ("Great gray owl", "Strix nebulosa", "great grey owl, great gray owl, Strix nebulosa"),
    ("Snowy owl", "Bubo scandiacus", None),
    ("Barn owl", "Tyto alba", None),
    ("Emperor penguin", "Aptenodytes forsteri", None),
    ("King penguin", "Aptenodytes patagonicus", "king penguin, Aptenodytes patagonica"),
    ("African penguin", "Spheniscus demersus", None),
    ("Mute swan", "Cygnus olor", None),
    ("Black swan", "Cygnus atratus", "black swan, Cygnus atratus"),
    ("Mallard", "Anas platyrhynchos", None),
    ("Canada goose", "Branta canadensis", None),
    ("Greater flamingo", "Phoenicopterus roseus", "flamingo"),
    ("Scarlet macaw", "Ara macao", None),
    ("Blue-and-yellow macaw", "Ara ararauna", None),
    ("Sulphur-crested cockatoo", "Cacatua galerita", "sulphur-crested cockatoo, Kakatoe galerita, Cacatua galerita"),
    ("Atlantic puffin", "Fratercula arctica", None),
    ("Ruby-throated hummingbird", "Archilochus colubris", "hummingbird"),
    ("Great blue heron", "Ardea herodias", None),
    ("Ostrich", "Struthio camelus", None),
    ("Emu", "Dromaius novaehollandiae", None),
    ("Peacock", "Pavo cristatus", None),
    ("Wild turkey", "Meleagris gallopavo", None),
    ("Common raven", "Corvus corax", None),
    ("Monarch butterfly", "Danaus plexippus", "monarch, monarch butterfly, milkweed butterfly, Danaus plexippus"),
    ("Cabbage white butterfly", "Pieris rapae", "cabbage butterfly"),
    ("Blue morpho butterfly", "Morpho menelaus", None),
    ("Seven-spot ladybug", "Coccinella septempunctata", "ladybug, ladybeetle, lady beetle, ladybird, ladybird beetle"),
    ("Green darner dragonfly", "Anax junius", "dragonfly, darning needle, devil's darning needle, sewing needle, snake feeder, snake doctor, mosquito hawk, skeeter hawk"),
    ("Western honey bee", "Apis mellifera", "bee"),
    ("Leafcutter ant", "Atta cephalotes", "ant, emmet, pismire"),
    ("Praying mantis", "Mantis religiosa", None),
    ("European stag beetle", "Lucanus cervus", None),
    ("Sacred dung beetle", "Scarabaeus sacer", "dung beetle"),
    ("Goliath beetle", "Goliathus goliatus", None),
    ("Southern black widow", "Latrodectus mactans", None),
    ("Barn spider", "Araneus cavaticus", "barn spider, Araneus cavaticus"),
    ("Golden silk orb-weaver", "Trichonephila clavipes", None),
    ("Carolina wolf spider", "Hogna carolinensis", "wolf spider, hunting spider"),
    ("Emperor scorpion", "Pandinus imperator", None),
    ("Giant Pacific octopus", "Enteroctopus dofleini", None),
    ("Common octopus", "Octopus vulgaris", "octopus"),
    ("Moon jellyfish", "Aurelia aurita", "jellyfish"),
    ("Common starfish", "Asterias rubens", "starfish, sea star"),
    ("American lobster", "Homarus americanus", "American lobster, Northern lobster, Maine lobster, Homarus americanus"),
    ("Dungeness crab", "Metacarcinus magister", "Dungeness crab, Cancer magister"),
    ("Fiddler crab", "Uca pugnax", "fiddler crab"),
    ("European hermit crab", "Pagurus bernhardus", "hermit crab"),
    ("Blue crab", "Callinectes sapidus", None),
    ("Caribbean spiny lobster", "Panulirus argus", "spiny lobster, langouste, rock lobster, crawfish, crayfish, sea crawfish"),
    ("Great white shark", "Carcharodon carcharias", "great white shark, white shark, man-eater, man-eating shark, Carcharodon carcharias"),
    ("Whale shark", "Rhincodon typus", None),
    ("Tiger shark", "Galeocerdo cuvier", "tiger shark, Galeocerdo cuvieri"),
    ("Great hammerhead shark", "Sphyrna mokarran", "hammerhead, hammerhead shark"),
    ("Oceanic manta ray", "Mobula birostris", None),
    ("Common stingray", "Dasyatis pastinaca", "stingray"),
    ("Atlantic torpedo ray", "Tetronarce nobiliana", "electric ray, crampfish, numbfish, torpedo"),
    ("Atlantic salmon", "Salmo salar", None),
    ("Ocellaris clownfish", "Amphiprion ocellaris", "anemone fish"),
    ("Goldfish", "Carassius auratus", "goldfish, Carassius auratus"),
    ("Lined seahorse", "Hippocampus erectus", "seahorse"),
    ("Atlantic bluefin tuna", "Thunnus thynnus", None),
    ("Green sea turtle", "Chelonia mydas", None),
    ("Leatherback sea turtle", "Dermochelys coriacea", "leatherback turtle, leatherback, leathery turtle, Dermochelys coriacea"),
    ("Loggerhead sea turtle", "Caretta caretta", "loggerhead, loggerhead turtle, Caretta caretta"),
    ("Eastern box turtle", "Terrapene carolina", "box turtle, box tortoise"),
    ("American alligator", "Alligator mississippiensis", None),
    ("Komodo dragon", "Varanus komodoensis", None),
    ("Green iguana", "Iguana iguana", None),
    ("Veiled chameleon", "Chamaeleo calyptratus", None),
    ("Ball python", "Python regius", None),
    ("King cobra", "Ophiophagus hannah", None),
    ("Green anaconda", "Eunectes murinus", None),
    ("Eastern diamondback rattlesnake", "Crotalus adamanteus", "diamondback, diamondback rattlesnake, Crotalus adamanteus"),
    ("Dyeing poison dart frog", "Dendrobates tinctorius", None),
    ("American bullfrog", "Lithobates catesbeianus", "bullfrog, Rana catesbeiana"),
    ("Red-eyed tree frog", "Agalychnis callidryas", "tree frog, tree-frog"),
    ("Axolotl", "Ambystoma mexicanum", None),
    ("Fire salamander", "Salamandra salamandra", None),
    ("Common toad", "Bufo bufo", None),
    ("African clawed frog", "Xenopus laevis", None),
    ("Sea cucumber", "Apostichopus japonicus", None),
    ("Peacock mantis shrimp", "Odontodactylus scyllarus", None),
    ("Chambered nautilus", "Nautilus pompilius", None),
    ("Giant clam", "Tridacna gigas", None),
    ("Garden snail", "Cornu aspersum", None),
    ("European earthworm", "Lumbricus terrestris", None),
    ("Mexican red-knee tarantula", "Brachypelma hamorii", None),
    ("Indian stick insect", "Carausius morosus", "walking stick, walkingstick, stick insect"),
    ("Field cricket", "Gryllus campestris", "cricket"),
    ("American grasshopper", "Schistocerca americana", None),
    ("Common eastern firefly", "Photinus pyralis", None),
    ("Luna moth", "Actias luna", None),
    ("Polyphemus moth", "Antheraea polyphemus", None),
]

def main():
    scientific_names = [item[1] for item in ANIMALS]
    common_names = [item[0].casefold() for item in ANIMALS]

    if len(ANIMALS) != 151:
        raise ValueError(f"Expected 151 animals, but found {len(ANIMALS)}.")

    if len(set(scientific_names)) != 151:
        raise ValueError("Duplicate scientific names found. Please check the list.")

    if len(set(common_names)) != 151:
        raise ValueError("Duplicate common names found. Please check the list.")

    print("Checking the model's actual ImageNet labels...")
    model_config = AutoConfig.from_pretrained("google/vit-base-patch16-224")
    available_labels = set(model_config.id2label.values())

    categories = []
    for common_name, scientific_name, proposed_label in ANIMALS:
        # Only mark a category supported if its label exactly exists in the model.
        matched_label = proposed_label if proposed_label in available_labels else None
        categories.append({
            "name": common_name,
            "scientific_name": scientific_name,
            "model_label": matched_label,
            "supported_by_current_model": matched_label is not None
        })

    database = {
        "source": "Curated animal collection; model labels from ImageNet-1k",
        "target_total": 151,
        "model": "google/vit-base-patch16-224",
        "categories": categories
    }

    output_path = Path("data/animal_categories.json")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(database, file, indent=4, ensure_ascii=False)

    supported = sum(item["supported_by_current_model"] for item in categories)
    print("Critter Club animal database created!")
    print(f"Total categories: {len(categories)}")
    print(f"Mapped to an ImageNet model label: {supported}")
    print(f"Not directly mapped to this model: {len(categories) - supported}")
    print(f"Saved to: {output_path}")

if __name__ == "__main__":
    main()
