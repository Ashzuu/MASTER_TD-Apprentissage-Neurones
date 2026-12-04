text_fr = [
    "On était à table, et la conversation roulait, brûlante de toutes les passions, les passions de l'époque, passions d'autant plus terribles, vivantes et acharnées dans le Midi que depuis cinq cents ans les haines religieuses venaient en aide aux haines politiques.",
    "Et après cette phrase arrondie, Villefort, pour juger de l'effet de sa faconde, regarda les convives, comme, après une phrase équivalente, il aurait au parquet regardé l'auditoire.",
    "En ce moment, et comme si le hasard n'avait attendu que l'émission du souhait de Villefort pour que ce souhait fût exaucé, un valet de chambre entra et lui dit quelques mots à l'oreille.",
    "Villefort quitta alors la table en s'excusant, et revint quelques instants après, le visage ouvert et les lèvres souriantes.",
    "Il commença par l'orgueil, qui est une suite de l'espoir et une conscience de l'innocence; puis il en vint à douter de son innocence, ce qui ne justifiait pas mal les idées du gouverneur sur l'aliénation mentale;",
    "Il supplia un jour le geôlier de demander pour lui un compagnon, quel qu'il fût, ce compagnon dût-il être cet abbé fou dont il avait entendu parler.",
    "Toutes les idées pieuses éparses dans le monde, et que glanent les malheureux courbés par la destinée, vinrent alors rafraîchir son esprit; il se rappela les prières que lui avait apprises sa mère, et leur trouva un sens jadis ignoré de lui;",
    "À force de se dire à lui-même, à propos de ses ennemis, que le calme était la mort, et qu'à celui qui veut punir cruellement il faut d'autres moyens que la mort, il tomba dans l'immobilité morne des idées de suicide",
    "Dès que cette pensée eut germé dans l'esprit du jeune homme, il devint plus doux, plus souriant; il s'arrangea mieux de son lit dur et de son pain noir, mangea moins, ne dormit plus, et trouva à peu près supportable ce reste d'existence qu'il était sûr de laisser là quand il voudrait, comme on laisse un vêtement usé.",
    "Deux fois le jour, par la petite ouverture grillée qui ne lui laissait apercevoir que le ciel, il jetait ses vivres, d'abord gaiement, puis avec réflexion, puis avec regret; il lui fallut le souvenir du serment qu'il s'était fait pour avoir la force de poursuivre ce terrible dessein."
]

text_en = [
    "One morning, when Gregor Samsa woke from troubled dreams, he found himself transformed in his bed into a horrible vermin.",
    "Only then would he consider what to do next, as he was well aware that he would not bring his thoughts to any sensible conclusions by lying in bed",
    "After a while he had already moved so far across that it would have been hard for him to keep his balance if he rocked too hard.",
    "And more because these thoughts had made him upset than through any proper decision, he swang himself with all his force out of the bed.",
    "His fall was softened a little by the carpet, and Gregor’s back was also more elastic than he had thought, which made the sound muffled and not too noticeable.",
    "The chief clerk now raised his voice, “Mr. Samsa”, he called to him, “what is wrong? You barricade yourself in your room, give us no more than yes or no for an answer, you are causing serious and unnecessary concern to your parents and you fail",
    "I am astonished, quite astonished. I thought I knew you as a calm and sensible person, and now you suddenly seem to be showing off with peculiar whims.",
    "This morning, your employer did suggest a possible reason for your failure to appear, it’s true—it had to do with the money that was recently entrusted to you—but I came near to giving him my word of honour that that could not be the right explanation. But now",
    "Just a moment. Be patient! It’s not quite as easy as I’d thought. I’m quite alright now, though. It’s shocking, what can suddenly happen to a person! I was quite alright last night",
    "And while Gregor gushed out these words, hardly knowing what he was saying, he made his way over to the chest of drawers—this was easily done, probably because of the practise he had already had in bed"
]

text_it = [
    "Chi si parte dalla marina del Finale, e su pel fianco dell'Appennino va verso le Langhe, si arresta trafelando ogni tratto a ripigliar lena, e a vedere quanta sarà ancora la salita, e quanto s'è scostato",
    "Giù per le selve fumano le carboniere da mille siti. Le donne, colle ceste del mangiare in capo, s'affrettano verso quelle, pei dirotti sentieri; e ti guardano fantasticando sull'esser tuo: gli uomini, a mo' di brusco",
    "Lieto o animoso. Non ti paia d'essere capitato fra gente mezza barbara; chè se tu chiederai loro qualche servigio ti saranno cortesi, e interrogati ti additteranno i ripari di pietre ferrigne, fatti",
    "Uno dei borghi di quella vallata, in cui per amenità di postura e pel genio allegro degli abitanti, facesse di quei tempi più bello stare, era quello di D…. bagnato dalle acque della Bormida, che ivi scorre con curve",
    "La via onde si arriva su questo, serpeggia con repentine svolte per l'erta; e sebbene non tutta a petto, è di molta fatica a salirla. Ma come uno è sulla cima si sente rinato. Piace",
    "Sfasciate; e mentre si direbbe che questa o quella delle tante porte sia lì per aprirsi, dura sempre una quiete altissima, interrotta solo dalle ventate che empiono",
    "Abitanti del piano; sale ogni giorno il colle a caricare quel vecchio arnese; e il suo è il solo passo che rompa il silenzio dell'antica parrocchia, sempre vuota come",
    "Questo gruppo di case per essere stato sede dei feudatari della terra si chiamava il castello; e gli abitanti venuti dopo costoro, padroni della parte più vasta e ubertosa del paese, erano tutti signori.",
    "Nei vichi a piè del colle, le famiglie agiate e le case di bell'aspetto erano poche; ma in quello della riva sinistra del torrente se ne vedeva una, notevole per la grandezza, e più alta di tutto un piano",
    "A qualcuna di quelle finestre appariva talvolta una donna, cui si leggeva in faccia lo sconsolato pensiero di trovar quella casa troppo vasta per la sua poca famiglia; e i popolani della via la salutavano con rispettosa dimestichezza."
]

import os

letterChosen = ["q", "h", "w", "z", "u", "y"]

LANGUAGES = {
    "fr": (text_fr, [1, 0, 0]),
    "en": (text_en, [0, 1, 0]),
    "it": (text_it, [0, 0, 1]),
}


def calc_frequency_sentence(query: str, letters: list[str] = letterChosen) -> list[float]:
    """Calcule la fréquence d'apparition de chaque lettre prédéfinie dans une phrase."""
    freq = {letter: 0 for letter in letters}
    count = 0
    for char in query.lower():
        if char != " ":
            count += 1
        if char in freq:
            freq[char] += 1

    if count == 0:
        return [0.0 for _ in letters]

    return [freq[letter] / count for letter in letters]


def calc_frequency_for_train(
    output_path: str | None = None,
) -> list[tuple[list[float], list[int]]]:
    """Construit le jeu de données (10 phrases par langue) et l'écrit au format FANN."""
    dataset: list[tuple[list[float], list[int]]] = []

    for lang, (sentences, target) in LANGUAGES.items():
        for sentence in sentences:
            frequencies = calc_frequency_sentence(sentence)
            dataset.append((frequencies, target))

    if output_path is None:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        output_path = os.path.join(base_dir, "data", "lang.data")

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        num_examples = len(dataset)
        num_inputs = len(letterChosen)
        num_outputs = len(LANGUAGES)
        f.write(f"{num_examples} {num_inputs} {num_outputs}\n")
        for inputs, outputs in dataset:
            f.write(" ".join(f"{val:.6f}" for val in inputs) + "\n")
            f.write(" ".join(str(val) for val in outputs) + "\n")

    return dataset


if __name__ == "__main__":
    # data = calc_frequency_for_train()
    # print(f"Jeu de données généré avec {len(data)} exemples ({len(letterChosen)} entrées, {len(LANGUAGES)} sorties).")
    print(calc_frequency_sentence("sopra di esse a guisa d'un patto, stretto cautamente fra quel popolo, in età di poca concordia. Dico così perchè D…. se ne sta diviso in tre vichi; dei quali due giacciono in riva all'acque, di maniera che"))
    print(calc_frequency_sentence("Nous ne pouvons résister au besoin de signaler, pour terminer cette note, quelques-uns de ces actes de vandalisme qui tous les jours sont projetés, débattus"))
    print(calc_frequency_sentence("The dim roar of London was like the bourdon note of a distant organ. In the centre of the room, clamped to an upright easel, stood the full-length portrait of a young man"))




