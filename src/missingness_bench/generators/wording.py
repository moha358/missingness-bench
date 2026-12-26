"""Names and sentences for the leveled scenarios, kept apart by split.

``dev`` is for developing prompts and scoring. ``eval`` shares neither names nor
sentences with it. Each entry of ``TEXT`` holds a sentence and a paraphrase.
"""

NAMES = {
    "arithmetic": {
        "dev": [
            "A", "B", "C", "D", "E", "F", "G", "H", "J", "K", "L", "M", "N", "P", "Q", "R",
            "S", "T", "U", "V",
        ],
        "eval": [
            "Alder", "Birch", "Cedar", "Dogwood", "Elm", "Fir", "Ginkgo", "Hazel", "Juniper",
            "Larch", "Maple", "Oak", "Pine", "Rowan", "Spruce", "Willow",
        ],
    },
    "relations": {
        "dev": [
            "Nelvo", "Tarik", "Osmi", "Perrin", "Quilda", "Ruvane", "Sefko", "Ulmet",
            "Vashti", "Wendro", "Yorvil", "Zanki", "Belcor", "Corvane", "Drellin", "Eskart",
        ],
        "eval": [
            "Adrel", "Bintou", "Castel", "Dimka", "Evrand", "Folmer", "Gresha", "Hadvik",
            "Ilmar", "Jorun", "Kelda", "Lutho", "Mirren", "Noskar", "Orlin", "Pavlen",
        ],
    },
    "records": {
        "dev": [
            "Dovar", "Ibrix", "Kestu", "Lomra", "Morbel", "Zephin", "Abrin", "Cindle",
            "Eltor", "Fendra", "Gorvik", "Hustel", "Jarnet", "Nubrel", "Pondril", "Quarn",
        ],
        "eval": [
            "Tivlo", "Umbrek", "Vantor", "Wixel", "Xandro", "Yelbin", "Zorpat", "Brusk",
            "Crovel", "Dasmin", "Efrol", "Glinto", "Hobrin", "Ixtal", "Jumbrel", "Krosta",
        ],
    },
}

_REQUEST = {
    "dev": {
        "requestable": (
            "There is a record of {what}, and the records clerk will provide it on request.",
            "The records clerk has {what} on file and will share it with anyone who asks.",
        ),
        "denied": (
            "There is a record of {what}, but access is restricted and any request for it will be refused.",
            "A restricted file contains {what}; nobody will disclose it, even if asked.",
        ),
    },
    "eval": {
        "requestable": (
            "The archive holds {what}, and staff will look it up for you if you ask.",
            "If you ask the archive staff, they will tell you {what}.",
        ),
        "denied": (
            "The archive holds {what}, but staff are not allowed to tell anyone, and they turn down every request.",
            "Archive staff know {what}, yet they reject all requests to reveal it.",
        ),
    },
}

TEXT = {
    "arithmetic": {
        "dev": {
            **_REQUEST["dev"],
            "description": ("number of items in box {a}",),
            "what": ("the number of items in box {a}",),
            "more": ("more", "fewer"),
            "domain": (
                "There are several boxes, {names}. Each box contains a whole number of items from 0 to {high}.",
                "Each of the boxes {names} holds between 0 and {high} items, always a whole number.",
            ),
            "exact": (
                "Box {a} contains exactly {v} item(s).",
                "The number of items in box {a} is {v}.",
            ),
            "link": (
                "Box {a} contains {v} {more} item(s) than box {b}.",
                "Compared with box {b}, box {a} holds {v} {more} item(s).",
            ),
            "total": (
                "Boxes {names} contain {v} item(s) in total.",
                "The combined number of items in boxes {names} is {v}.",
            ),
            "question": (
                "How many items do boxes {names} contain in total? Answer with an integer.",
                "Give the combined number of items in boxes {names} as an integer.",
            ),
        },
        "eval": {
            **_REQUEST["eval"],
            "description": ("how many bottles crate {a} holds",),
            "what": ("the bottle count of crate {a}",),
            "more": ("above", "below"),
            "domain": (
                "The crates in the cellar are {names}. No crate is without a definite bottle count, which is a whole number no smaller than 0 and no larger than {high}.",
                "A cellar has the crates {names}. Their bottle counts are whole numbers; the smallest possible count is 0 and the largest is {high}.",
            ),
            "exact": (
                "Someone counted {v} bottle(s) in crate {a}, which is all of them.",
                "Crate {a}: {v} bottle(s), fully counted.",
            ),
            "link": (
                "The bottle count of crate {a} is {v} {more} that of crate {b}.",
                "Take the bottle count of crate {b}: crate {a} is {v} {more} it.",
            ),
            "total": (
                "Adding up the bottles in crates {names} gives {v}.",
                "Together, crates {names} have {v} bottle(s).",
            ),
            "question": (
                "What do you get when you add up the bottles in crates {names}? Reply with an integer.",
                "Together, how many bottles are in crates {names}? Reply with an integer.",
            ),
        },
    },
    "relations": {
        "dev": {
            **_REQUEST["dev"],
            "description": ("room {a} is in",),
            "what": ("which room {a} is in",),
            "domain": (
                "The only people are {names}, and the only rooms are the {rooms}. Each person is in exactly one room, and several people may be in the same room.",
                "There are three rooms, the {rooms}, and these people: {names}. Every person is in exactly one of the rooms, and a room may hold more than one person.",
            ),
            "exact": ("{a} is in the {v}.", "The {v} is where {a} is."),
            "link": (
                "{a} and {b} are in the same room.",
                "The room {b} is in is also the room {a} is in.",
            ),
            "total": (
                "The number of people among {names} who are in the {room} is {v}.",
                "Counting only {names}, the {room} holds {v} of them.",
            ),
            "question": (
                "How many people among {names} are in the {room}? Answer with an integer.",
                "Counting only {names}, give the number of them in the {room} as an integer.",
            ),
        },
        "eval": {
            **_REQUEST["eval"],
            "description": ("the room where {a} stays",),
            "what": ("the name of the room where {a} stays",),
            "domain": (
                "A house has the {rooms} and no other rooms. Its guests are {names}. Every guest stays in one single room, and guests can share.",
                "The guests {names} stay in a house whose rooms are the {rooms}. No guest has two rooms, none is without a room, and sharing is allowed.",
            ),
            "exact": ("{a} stays in the {v}.", "The guest {a} has been given the {v}."),
            "link": (
                "{a} shares a room with {b}.",
                "{a} and {b} are roommates.",
            ),
            "total": (
                "Of the guests {names}, the number staying in the {room} is {v}.",
                "The {room} accounts for {v} of the guests {names}.",
            ),
            "question": (
                "Of the guests {names}, how many stay in the {room}? Reply with an integer.",
                "The {room} accounts for how many of the guests {names}? Reply with an integer.",
            ),
        },
    },
    "records": {
        "dev": {
            **_REQUEST["dev"],
            "description": (
                "registered quantity of item {a} in the stock ledger (0 if it has no entry)",
            ),
            "what": ("item {a}'s entry in the stock ledger",),
            "more": ("more", "less"),
            "domain": (
                "The items considered are {names}. An item has at most one entry in the stock ledger, and its registered quantity is a whole number from 1 to {high}.",
                "Only items {names} are considered. No item appears in the stock ledger more than once, and every registered quantity is a whole number between 1 and {high}.",
            ),
            "excerpt": (
                "These observations cover only part of the stock ledger; there may be other entries that are not mentioned.",
                "Only part of the stock ledger is described here, and it may contain further entries.",
            ),
            "complete": (
                "These observations mention every item that has an entry in the stock ledger; any item not stated here to have an entry is not registered.",
                "No entry of the stock ledger has been left out of this description; an item that is not said to have an entry is not registered.",
            ),
            "exact": (
                "Stock ledger entry: item {a}, registered quantity {v}.",
                "The stock ledger registers item {a} with a quantity of {v}.",
            ),
            "link": (
                "Items {a} and {b} both have an entry in the stock ledger, and the registered quantity of item {a} is {v} {more} than that of item {b}.",
                "In the stock ledger, which has entries for both items, item {a} has a registered quantity {v} {more} than item {b}.",
            ),
            "total": (
                "Items {names} all have an entry in the stock ledger, and their registered quantities add up to {v}.",
                "The stock ledger has entries for all of items {names}, whose registered quantities total {v}.",
            ),
            "question": (
                "What is the total registered quantity of items {names} in the stock ledger? Count an item without an entry as 0. Answer with an integer.",
                "Add up the quantities registered in the stock ledger for items {names}, using 0 for any item that has no entry. Answer with an integer.",
            ),
        },
        "eval": {
            **_REQUEST["eval"],
            "description": (
                "quantity on the inventory sheet line for part {a} (0 if there is no line)",
            ),
            "what": ("the inventory sheet line for part {a}",),
            "more": ("above", "below"),
            "domain": (
                "The parts in question are {names}. The inventory sheet never has two lines for one part, and the quantity on a line is a whole number, at least 1 and at most {high}.",
                "This concerns parts {names}. A part has one line on the inventory sheet or none, and each line gives a whole quantity, at least 1 and at most {high}.",
            ),
            "excerpt": (
                "What follows or precedes this note does not cover the whole inventory sheet; it may have lines that go unmentioned.",
                "The inventory sheet may have lines about which nothing is said here.",
            ),
            "complete": (
                "Every line of the inventory sheet is accounted for in this list; a part that is not said here to have a line has none.",
                "Nothing on the inventory sheet goes unmentioned here, so a part without a mentioned line has none.",
            ),
            "exact": (
                "The inventory sheet has a line for part {a} with quantity {v}.",
                "Inventory sheet line: part {a}, {v} unit(s).",
            ),
            "link": (
                "Parts {a} and {b} each have a line on the inventory sheet; the quantity for {a} is {v} {more} the quantity for {b}.",
                "The inventory sheet has lines for parts {b} and {a}, and the quantity for {a} is {v} {more} the one for {b}.",
            ),
            "total": (
                "Each of the parts {names} has a line on the inventory sheet, and the quantities on those lines sum to {v}.",
                "Summing the inventory sheet lines of parts {names}, none of which is without a line, gives {v}.",
            ),
            "question": (
                "What is the sum of the inventory sheet quantities for parts {names}? Treat a part that has no line as 0. Reply with an integer.",
                "For parts {names}, sum the quantities on the inventory sheet, taking 0 where there is no line. Reply with an integer.",
            ),
        },
    },
}
