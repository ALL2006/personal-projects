document.addEventListener("DOMContentLoaded", () => {
    const words = ["abandon", "ability", "abolish", "absence", "absolute", "absorbing", "abstract", "abundant", "abuse", "academic",
"academy", "accelerate", "accent", "accept", "access", "accommodation", "accompany", "accomplish", "accordingly", "account",
"accumulate", "accuracy", "accuse", "accustom", "achieve", "acknowledge", "acquaint", "acquire", "acre", "activate",
"adapt", "adequate", "adjust", "administration", "admire", "admission", "adopt", "advance", "advantage", "adventure",
"advertise", "advocate", "affect", "afford", "agency", "agenda", "aggressive", "agriculture", "alert", "algorithm",
"alien", "allocate", "allowance", "alternative", "ambition", "amend", "analysis", "ancestor", "ancient", "announce",
"annual", "anticipate", "anxiety", "apology", "apparent", "appeal", "appendix", "appetite", "applause", "applicant",
"application", "appoint", "appreciate", "approach", "appropriate", "approval", "approximate", "arbitrary", "archaeology", "architecture",
"argue", "arise", "arrange", "array", "arrest", "arrival", "artificial", "ascertain", "aspect", "assemble",
"assert", "assess", "assign", "assist", "associate", "assume", "assure", "astonish", "atmosphere", "attach",
"attempt", "attend", "attention", "attitude", "attract", "attribute", "auction", "audience", "author", "authority",
"automatic", "available", "avenue", "average", "avoid", "awake", "award", "aware", "awareness", "awful",
"balance", "bachelor", "bacteria", "barrier", "bargain", "barrel", "barren", "basis", "battery", "battle",
"beach", "beam", "bear", "beard", "beast", "beauty", "because", "become", "before", "begin",
"behavior", "behind", "being", "belief", "believe", "belong", "benefit", "besides", "better", "between",
"beyond", "bicycle", "biology", "bizarre", "black", "blade", "blank", "blessing", "blind", "block",
"board", "boast", "body", "boil", "bold", "bomb", "bond", "bonus", "book", "border",
"borrow", "boss", "both", "bother", "bottle", "bottom", "boundary", "bow", "bowl", "box",
"boy", "brain", "brake", "branch", "brand", "brave", "bread", "break", "breakfast", "breath",
"breathe", "breed", "brick", "bridge", "brief", "bright", "brilliant", "bring", "broad", "broadcast",
"brochure", "brother", "brown", "brush", "bubble", "budget", "build", "building", "bullet", "bunch",
"burden", "bureau", "burn", "burst", "bury", "bush", "business", "busy", "butcher", "butter",
"button", "buy", "buyer", "buzz", "cabin", "cabinet", "cable", "cafe", "calculate", "calendar",
"call", "calm", "camera", "camp", "campaign", "campus", "canal", "cancel", "cancer", "candidate",
"capital", "captain", "capture", "carbon", "card", "care", "career", "careful", "carpet", "carry",
"cartoon", "case", "cash", "cassette", "castle", "casual", "catalog", "catch", "category", "cattle",
"cause", "caution", "cave", "cease", "celebrate", "cell", "cemetery", "center", "century", "ceremony",
"certain", "certificate", "chain", "chair", "chairman", "challenge", "chamber", "chance", "change", "channel",
"chaos", "chapter", "character", "charge", "charity", "charm", "chart", "chase", "cheap", "cheat",
"check", "cheer", "cheese", "chemical", "chemist", "chemistry", "cheque", "chest", "chicken", "chief",
"child", "childhood", "chimney", "choice", "choose", "chop", "chronic", "church", "cigarette", "cinema",
"circle", "circus", "citizen", "city", "civil", "civilization", "claim", "clarify", "clash", "class",
"classic", "classify", "clay", "clean", "clear", "clerk", "clever", "client", "climate", "climb",
"clinic", "clock", "close", "cloth", "clothes", "cloud", "club", "clue", "coach", "coal",
"coast", "coat", "code", "coffee", "coincident", "collect", "college", "color", "column", "combine",
"come", "comfort", "command", "comment", "commercial", "commission", "commit", "committee", "common", "community"];
    let currentWord = "";
    let score = 0;

    const currentWordElement = document.getElementById("current-word");
    const inputWordElement = document.getElementById("input-word");
    const scoreElement = document.getElementById("score");

    function getRandomWord() {
        return words[Math.floor(Math.random() * words.length)];
    }

    function updateWord() {
        currentWord = getRandomWord();
        currentWordElement.textContent = currentWord;
    }

    inputWordElement.addEventListener("keyup", (e) => {
        if (e.key === 'Enter') {
            if (inputWordElement.value.trim().toLowerCase() === currentWord.toLowerCase()) {
                score++;
                scoreElement.textContent = score;
                inputWordElement.value = "";
                updateWord();
            } else {
                alert("输入错误，请重试！");
                inputWordElement.value = "";
            }
        }
    });

    updateWord();
});