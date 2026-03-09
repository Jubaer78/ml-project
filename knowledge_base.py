"""
ArtRAG — Art Knowledge Base
Curated WikiArt-style dataset of artworks, artists, and art movements.
"""

WIKIART_KNOWLEDGE = [

    # ══ Leonardo da Vinci ════════════════════════════════════════════════════
    {
        "title": "Mona Lisa",
        "artist": "Leonardo da Vinci",
        "year": "1503-1519",
        "style": "High Renaissance",
        "genre": "Portrait",
        "medium": "Oil on poplar panel",
        "location": "Louvre Museum, Paris",
        "description": (
            "The Mona Lisa is a half-length portrait by Leonardo da Vinci, the most famous "
            "painting in the world. It depicts Lisa Gherardini, wife of Florentine merchant "
            "Francesco del Giocondo. Leonardo used the sfumato technique — blending colours so "
            "subtly there is no perceptible transition — giving the portrait its mysterious, "
            "hazy quality. The subject's enigmatic smile and direct gaze have fascinated viewers "
            "for centuries. The atmospheric perspective in the landscape background was revolutionary. "
            "The painting measures 77 x 53 cm and hangs behind bulletproof glass at the Louvre, "
            "attracting approximately 6 million visitors annually. It was stolen by Vincenzo "
            "Peruggia in 1911 and recovered in 1913."
        ),
    },
    {
        "title": "The Last Supper",
        "artist": "Leonardo da Vinci",
        "year": "1495-1498",
        "style": "High Renaissance",
        "genre": "Religious mural",
        "medium": "Tempera on gypsum wall",
        "location": "Santa Maria delle Grazie, Milan",
        "description": (
            "The Last Supper (460 x 880 cm) was commissioned by Ludovico Sforza for the refectory "
            "of Santa Maria delle Grazie, Milan. It depicts John 13:21 — the moment Christ announces "
            "one apostle will betray him — capturing the psychological reactions of all 12 apostles. "
            "Leonardo's unusual choice of tempera on dry plaster instead of true fresco caused early "
            "deterioration. He spent approximately 3 years on it. The work uses single-point "
            "perspective converging on Christ's head. It is a UNESCO World Heritage Site and was "
            "meticulously restored between 1978 and 1999."
        ),
    },
    {
        "title": "Vitruvian Man",
        "artist": "Leonardo da Vinci",
        "year": "c. 1490",
        "style": "Renaissance",
        "genre": "Study / Drawing",
        "medium": "Pen and ink on paper",
        "location": "Gallerie dell'Accademia, Venice",
        "description": (
            "The Vitruvian Man (34 x 26 cm) depicts a nude male figure in two superimposed "
            "positions inscribed within both a circle and a square. It is based on ideal human "
            "proportions described by ancient Roman architect Vitruvius. It represents Leonardo's "
            "synthesis of art and science — the belief that man is the measure of all things. "
            "The work demonstrates his conviction that the human body follows mathematical ratios "
            "found throughout nature. It is rarely exhibited due to its fragility."
        ),
    },
    {
        "title": "Biography: Leonardo da Vinci",
        "artist": "Leonardo da Vinci",
        "year": "1452-1519",
        "style": "High Renaissance",
        "genre": "Biography",
        "medium": "N/A",
        "location": "Italy",
        "description": (
            "Leonardo di ser Piero da Vinci (April 15 1452 - May 2 1519) was an Italian polymath: "
            "painter, draughtsman, engineer, scientist, sculptor, and architect. Born illegitimately "
            "in Vinci, Tuscany, he trained under Andrea del Verrocchio in Florence. He invented "
            "the sfumato technique, pioneered chiaroscuro, and made major contributions to anatomy, "
            "botany, geology, and engineering. Over 7,000 pages of notebooks survive. Primary works: "
            "Mona Lisa, The Last Supper, Salvator Mundi, Vitruvian Man. He worked for Ludovico "
            "Sforza in Milan for 17 years and spent his final years in France under Francis I."
        ),
    },

    # ══ Vincent van Gogh ═════════════════════════════════════════════════════
    {
        "title": "The Starry Night",
        "artist": "Vincent van Gogh",
        "year": "1889",
        "style": "Post-Impressionism",
        "genre": "Landscape",
        "medium": "Oil on canvas",
        "location": "Museum of Modern Art (MoMA), New York",
        "description": (
            "Painted in June 1889 at the Saint-Paul-de-Mausole asylum, The Starry Night depicts "
            "a swirling night sky over a village with a prominent dark cypress tree. Van Gogh used "
            "bold swirling brushstrokes and vibrant blues and yellows to express emotion rather than "
            "literal reality. He wrote to his brother Theo about his desire to convey feeling through "
            "colour and movement. The spiral nebula-like cloud, crescent moon, and halos around "
            "eleven stars create a dreamlike, emotionally charged atmosphere. It has been at MoMA "
            "since 1941 and is one of the most recognised paintings in Western art."
        ),
    },
    {
        "title": "Sunflowers",
        "artist": "Vincent van Gogh",
        "year": "1888",
        "style": "Post-Impressionism",
        "genre": "Still Life",
        "medium": "Oil on canvas",
        "location": "National Gallery, London / Van Gogh Museum, Amsterdam",
        "description": (
            "Van Gogh's Sunflowers series used yellow extensively, exploring its symbolic meaning "
            "of gratitude and happiness. The Arles paintings were intended to decorate Paul Gauguin's "
            "room. He used impasto technique — thick paint with visible brushmarks — giving the "
            "flowers three-dimensional texture. He made multiple versions; the London and Amsterdam "
            "copies are most famous. The yellow paint in some versions has darkened to brown due to "
            "an unstable chrome yellow pigment he used."
        ),
    },
    {
        "title": "Bedroom in Arles",
        "artist": "Vincent van Gogh",
        "year": "1888",
        "style": "Post-Impressionism",
        "genre": "Interior",
        "medium": "Oil on canvas",
        "location": "Van Gogh Museum, Amsterdam",
        "description": (
            "Bedroom in Arles depicts van Gogh's own bedroom at the Yellow House in Arles, France. "
            "He painted three versions of this composition. The deliberately simplified perspective "
            "and flat, bold colours were intended to convey rest and sleep. He wrote to Theo that "
            "the colour should suggest 'absolute repose'. The room is sparsely furnished with a bed, "
            "two chairs, a small table, and his own paintings on the wall. The tilted floor and "
            "compressed perspective give the room a dreamlike, slightly disorienting quality."
        ),
    },
    {
        "title": "Biography: Vincent van Gogh",
        "artist": "Vincent van Gogh",
        "year": "1853-1890",
        "style": "Post-Impressionism",
        "genre": "Biography",
        "medium": "N/A",
        "location": "Netherlands / France",
        "description": (
            "Vincent Willem van Gogh (30 March 1853 - 29 July 1890) was a Dutch Post-Impressionist "
            "painter. In a decade he created approximately 2,100 artworks including about 860 oil "
            "paintings. His work is characterized by bold colours, emotional honesty, and expressive "
            "brushwork. He suffered from mental illness, famously cutting off part of his own ear "
            "after a breakdown in December 1888 in Arles. He sold only one painting during his "
            "lifetime and died at 37. His 800+ letters to brother Theo are a key document of art "
            "history. Major works: The Starry Night, Sunflowers, Bedroom in Arles, Irises, Portrait "
            "of Dr. Gachet. Posthumously became one of the most influential figures in Western art."
        ),
    },

    # ══ Pablo Picasso ════════════════════════════════════════════════════════
    {
        "title": "Guernica",
        "artist": "Pablo Picasso",
        "year": "1937",
        "style": "Cubism / Surrealism",
        "genre": "History Painting",
        "medium": "Oil on canvas",
        "location": "Museo Reina Sofia, Madrid",
        "description": (
            "Guernica (349 x 776 cm) was created in response to the April 1937 Nazi bombing of "
            "Guernica, a Basque town in Spain, during the Spanish Civil War. Painted in grey, black "
            "and white, it depicts a screaming horse, a raging bull, a mother holding a dead baby, "
            "a dismembered soldier, screaming faces, and flames. The Cubist fragmentation amplifies "
            "the chaos and horror of war. Picasso refused to allow the painting to return to Spain "
            "until democracy was restored after Franco's dictatorship. It arrived in Madrid in 1981 "
            "and is one of the most powerful anti-war statements in modern art."
        ),
    },
    {
        "title": "Les Demoiselles d'Avignon",
        "artist": "Pablo Picasso",
        "year": "1907",
        "style": "Proto-Cubism",
        "genre": "Figure painting",
        "medium": "Oil on canvas",
        "location": "Museum of Modern Art (MoMA), New York",
        "description": (
            "Les Demoiselles d'Avignon (243 x 233 cm) is the proto-Cubist work that launched the "
            "modernist revolution. It depicts five nude female figures in fractured, angular forms "
            "influenced by African masks and Iberian sculpture. Picasso abandoned perspective and "
            "classical beauty entirely, depicting faces from multiple angles simultaneously. "
            "Contemporaries including Matisse and Braque were shocked by it. The work was kept "
            "private for nine years before public exhibition in 1916 and directly led Picasso and "
            "Braque to develop Cubism."
        ),
    },
    {
        "title": "Biography: Pablo Picasso",
        "artist": "Pablo Picasso",
        "year": "1881-1973",
        "style": "Cubism",
        "genre": "Biography",
        "medium": "N/A",
        "location": "Spain / France",
        "description": (
            "Pablo Ruiz Picasso (25 October 1881 - 8 April 1973) was a Spanish painter, sculptor, "
            "printmaker, and ceramicist who spent most of his life in France. He co-founded Cubism "
            "with Georges Braque around 1907, invented constructed sculpture, and co-invented "
            "collage. His career spanned 80+ years and included 20,000+ works. His Blue Period "
            "(1901-1904) depicted poverty in melancholy blue tones; his Rose Period (1904-1906) "
            "used warmer hues and circus subjects. Major works: Guernica, Les Demoiselles d'Avignon, "
            "Three Musicians. He is widely considered the most influential artist of the 20th century."
        ),
    },

    # ══ Claude Monet ════════════════════════════════════════════════════════
    {
        "title": "Impression, Sunrise",
        "artist": "Claude Monet",
        "year": "1872",
        "style": "Impressionism",
        "genre": "Landscape",
        "medium": "Oil on canvas",
        "location": "Musee Marmottan Monet, Paris",
        "description": (
            "Impression, Sunrise depicted the harbour of Le Havre, France at dawn with a small "
            "orange-red sun reflected in misty water. First shown at the 1874 'Exhibition of the "
            "Impressionists' in Paris, the term Impressionism was coined disparagingly by critic "
            "Louis Leroy who mocked its lack of detail. The work captures a fleeting moment of "
            "atmospheric light using loose brushwork and visible paint strokes which became defining "
            "characteristics of the Impressionist style. The orange disc of the sun and its "
            "shimmering reflection are the brightest elements against the grey-blue mist."
        ),
    },
    {
        "title": "Water Lilies",
        "artist": "Claude Monet",
        "year": "1896-1926",
        "style": "Impressionism",
        "genre": "Landscape / Series",
        "medium": "Oil on canvas",
        "location": "Orangerie Museum, Paris / MoMA, New York",
        "description": (
            "Water Lilies is a series of approximately 250 oil paintings depicting Monet's flower "
            "garden at his home in Giverny — specifically the lily pond he designed and built. "
            "They were the main focus of his artistic production during the last 30 years of his "
            "life. Eight large-scale panels are permanently displayed at the Orangerie Museum in "
            "Paris as an immersive environment, installed according to Monet's instructions. The "
            "works capture light, reflection, and the sensation of being enveloped by water. "
            "He continued painting even as cataracts severely affected his vision."
        ),
    },
    {
        "title": "Biography: Claude Monet",
        "artist": "Claude Monet",
        "year": "1840-1926",
        "style": "Impressionism",
        "genre": "Biography",
        "medium": "N/A",
        "location": "France",
        "description": (
            "Oscar-Claude Monet (14 November 1840 - 5 December 1926) was a French Impressionist "
            "painter and key founder of French Impressionism. He consistently painted en plein air "
            "(outdoors) to capture natural light and created many series of the same subject at "
            "different times of day and season: Haystacks (25 paintings), Rouen Cathedral (30), "
            "Water Lilies (250). He purchased a house in Giverny in 1883 and designed his famous "
            "garden with the lily pond. Despite cataracts darkening his vision from 1908, he "
            "continued painting until his death at age 86."
        ),
    },

    # ══ Michelangelo ════════════════════════════════════════════════════════
    {
        "title": "The Creation of Adam",
        "artist": "Michelangelo",
        "year": "c. 1508-1512",
        "style": "High Renaissance",
        "genre": "Ceiling Fresco",
        "medium": "Fresco",
        "location": "Sistine Chapel, Vatican City",
        "description": (
            "The Creation of Adam is part of Michelangelo's 40 x 14 metre Sistine Chapel ceiling "
            "(1508-1512). It depicts the biblical moment God gives life to Adam. God — a bearded "
            "elderly man wrapped in a cloak with surrounding angels — reaches toward the languid "
            "Adam who lies on barren earth. Their nearly-touching fingers have become one of the "
            "most replicated images in the world. Michelangelo painted the vast ceiling largely "
            "alone while lying on scaffolding, a feat of extraordinary physical and artistic "
            "endurance that took four years."
        ),
    },
    {
        "title": "David",
        "artist": "Michelangelo",
        "year": "1501-1504",
        "style": "High Renaissance",
        "genre": "Sculpture",
        "medium": "Marble",
        "location": "Galleria dell'Accademia, Florence",
        "description": (
            "David is a 5.17-metre marble sculpture by Michelangelo depicting the biblical hero "
            "before his battle with Goliath. Carved from a single block of Carrara marble that had "
            "been abandoned for 25 years, it depicts David in tense anticipation — muscles coiled, "
            "expression focused — rather than after the battle as earlier artists depicted. The "
            "proportions are slightly distorted (oversized head and hands) to look correct when "
            "viewed from below. Placed outside the Palazzo della Signoria in 1504, it became a "
            "symbol of Florentine civic pride. Moved indoors in 1873 to protect it from weather."
        ),
    },
    {
        "title": "Biography: Michelangelo",
        "artist": "Michelangelo",
        "year": "1475-1564",
        "style": "High Renaissance / Mannerism",
        "genre": "Biography",
        "medium": "N/A",
        "location": "Italy",
        "description": (
            "Michelangelo di Lodovico Buonarroti Simoni (6 March 1475 - 18 February 1564) was an "
            "Italian sculptor, painter, architect, and poet of the High Renaissance. He is "
            "considered one of the greatest visual artists in history. Despite considering himself "
            "primarily a sculptor, his painted Sistine Chapel ceiling is one of history's greatest "
            "achievements. He also designed the dome of St. Peter's Basilica. Key works: Pieta "
            "(1498-1499), David (1501-1504), Sistine Chapel ceiling (1508-1512), The Last Judgment "
            "(1536-1541). He was the first Western artist to receive a biography during his lifetime."
        ),
    },

    # ══ Rembrandt ════════════════════════════════════════════════════════════
    {
        "title": "The Night Watch",
        "artist": "Rembrandt van Rijn",
        "year": "1642",
        "style": "Dutch Golden Age / Baroque",
        "genre": "Group Portrait",
        "medium": "Oil on canvas",
        "location": "Rijksmuseum, Amsterdam",
        "description": (
            "The Night Watch (363 x 437 cm) is Rembrandt's 1642 masterpiece and the centerpiece "
            "of the Rijksmuseum. Its fame rests on colossal size, masterful chiaroscuro, and "
            "unprecedented sense of motion in a group portrait. It depicts militia Captain Frans "
            "Banninck Cocq (in black) and Lieutenant Willem van Ruytenburch (in yellow) leading "
            "their company. Rembrandt's dramatic lighting picks out key figures from deep shadow. "
            "A mysteriously lit small girl appears in the middle ground. The work was trimmed on "
            "all sides in the 18th century to fit a new location, losing two figures on the left."
        ),
    },
    {
        "title": "Biography: Rembrandt van Rijn",
        "artist": "Rembrandt van Rijn",
        "year": "1606-1669",
        "style": "Dutch Golden Age / Baroque",
        "genre": "Biography",
        "medium": "N/A",
        "location": "Netherlands",
        "description": (
            "Rembrandt Harmenszoon van Rijn (15 July 1606 - 4 October 1669) was a Dutch Golden Age "
            "painter, printmaker, and draughtsman. He is considered one of the greatest visual "
            "artists in history and the most important in Dutch art history. Known for mastery of "
            "chiaroscuro and psychological depth in portraiture, he created over 300 paintings, "
            "300 etchings, and 2,000 drawings. His approximately 100 self-portraits form an "
            "unparalleled visual autobiography. He declared bankruptcy in 1656. Key works: The "
            "Night Watch, Anatomy Lesson of Dr. Nicolaes Tulp, The Jewish Bride."
        ),
    },

    # ══ Frida Kahlo ══════════════════════════════════════════════════════════
    {
        "title": "The Two Fridas",
        "artist": "Frida Kahlo",
        "year": "1939",
        "style": "Surrealism / Mexican folk art",
        "genre": "Double Self-Portrait",
        "medium": "Oil on canvas",
        "location": "Museo de Arte Moderno, Mexico City",
        "description": (
            "The Two Fridas (173.5 x 173 cm) is Kahlo's largest work, depicting two versions of "
            "herself side by side. The European Frida (Victorian white dress) holds a small "
            "portrait of Diego Rivera as a child; the Mexican Frida (Tehuana dress) holds scissors "
            "and has cut the vein connecting them. Both hearts are exposed — the European Frida's "
            "is broken and bleeding; the Mexican Frida's is whole. Painted during her 1939 divorce "
            "from Rivera, it expresses her dual cultural identity and emotional pain."
        ),
    },
    {
        "title": "Biography: Frida Kahlo",
        "artist": "Frida Kahlo",
        "year": "1907-1954",
        "style": "Surrealism / Magical Realism",
        "genre": "Biography",
        "medium": "N/A",
        "location": "Mexico",
        "description": (
            "Magdalena Carmen Frida Kahlo y Calderon (6 July 1907 - 13 July 1954) was a Mexican "
            "painter known for self-portraits blending Mexican folk art with Surrealism to explore "
            "identity, pain, gender, and postcolonialism. A near-fatal bus accident at 18 led to "
            "30+ operations and lifelong pain. She began painting during her recovery. 55 of her "
            "143 paintings are self-portraits. She had a turbulent marriage to muralist Diego Rivera "
            "(married twice). Andre Breton described her work as 'a ribbon around a bomb.' Her "
            "childhood home, Casa Azul (Blue House) in Coyoacan, is now a museum."
        ),
    },

    # ══ Vermeer ══════════════════════════════════════════════════════════════
    {
        "title": "Girl with a Pearl Earring",
        "artist": "Johannes Vermeer",
        "year": "c. 1665",
        "style": "Dutch Golden Age",
        "genre": "Tronie (portrait study)",
        "medium": "Oil on canvas",
        "location": "Mauritshuis, The Hague",
        "description": (
            "Often called the 'Mona Lisa of the North', Girl with a Pearl Earring (44.5 x 39 cm) "
            "is a tronie — a Dutch Golden Age portrait depicting an unidentified figure. The girl "
            "wears a large teardrop-shaped pearl earring and an exotic turban-style headscarf. "
            "Vermeer's plain dark background creates a luminous theatrical contrast. Her half-turned "
            "gaze and parted lips suggest spontaneity and intimacy. The identity of the model has "
            "never been established. The work inspired Tracy Chevalier's 1999 novel and the 2003 "
            "film starring Scarlett Johansson."
        ),
    },
    {
        "title": "Biography: Johannes Vermeer",
        "artist": "Johannes Vermeer",
        "year": "1632-1675",
        "style": "Dutch Golden Age",
        "genre": "Biography",
        "medium": "N/A",
        "location": "Delft, Netherlands",
        "description": (
            "Johannes Vermeer (October 1632 - December 1675) was a Dutch Golden Age painter "
            "specialising in domestic interior scenes of middle-class life. Working in Delft his "
            "entire life, he produced only 34-36 known paintings. He is known for masterful use "
            "of light — especially light from a window — and for the serene, intimate quality of "
            "his scenes. He likely used a camera obscura to achieve his precise compositions. "
            "Key works: Girl with a Pearl Earring, The Milkmaid, Woman Reading a Letter, The Art "
            "of Painting. He died in debt at 43, leaving 11 children."
        ),
    },

    # ══ Salvador Dali ════════════════════════════════════════════════════════
    {
        "title": "The Persistence of Memory",
        "artist": "Salvador Dali",
        "year": "1931",
        "style": "Surrealism",
        "genre": "Surrealist Landscape",
        "medium": "Oil on canvas",
        "location": "Museum of Modern Art (MoMA), New York",
        "description": (
            "Also known as 'The Melting Watches', this small (24 x 33 cm) 1931 painting by "
            "Salvador Dali depicts melting pocket watches in a Catalan coastal landscape at Cap "
            "de Creus near Dali's home. Dali claimed it was inspired by melting Camembert cheese "
            "in the sun. The drooping watches challenge our perception of time: one hangs off a "
            "table edge, another drapes over a distorted human form, a third rests face-down "
            "covered in ants — a Dali symbol of decay. Despite its iconic status it measures "
            "only 24 x 33 cm. It is the most recognisable work of Surrealism."
        ),
    },
    {
        "title": "Biography: Salvador Dali",
        "artist": "Salvador Dali",
        "year": "1904-1989",
        "style": "Surrealism",
        "genre": "Biography",
        "medium": "N/A",
        "location": "Spain / France / USA",
        "description": (
            "Salvador Domingo Felipe Jacinto Dali i Domenech (11 May 1904 - 23 January 1989) was "
            "a Spanish Surrealist artist known for striking and bizarre images in his work. Born "
            "in Figueres, Catalonia, he trained at the Real Academia de Bellas Artes de San "
            "Fernando in Madrid. He joined the Surrealist movement in 1929. He was known for his "
            "flamboyant personality, eccentric behaviour, and the iconic upturned waxed moustache. "
            "He worked in painting, film, sculpture, and photography. Key works: The Persistence "
            "of Memory, The Elephants, Swans Reflecting Elephants, Dream Caused by the Flight of "
            "a Bee. He founded the Dali Theatre and Museum in Figueres in 1974."
        ),
    },

    # ══ Sandro Botticelli ════════════════════════════════════════════════════
    {
        "title": "The Birth of Venus",
        "artist": "Sandro Botticelli",
        "year": "c. 1484-1486",
        "style": "Early Renaissance",
        "genre": "Mythological painting",
        "medium": "Tempera on canvas",
        "location": "Uffizi Gallery, Florence",
        "description": (
            "The Birth of Venus by Botticelli (172.5 x 278.9 cm) depicts the goddess Venus "
            "emerging from the sea as a full-grown woman on a giant scallop shell, blown to shore "
            "by wind gods Zephyrus and Chloris while a Hora holds out a flowered cloak. Likely "
            "commissioned by Lorenzo di Pierfrancesco de Medici, it is one of the most celebrated "
            "Renaissance works. Notable for depicting a pagan nude in an era of Christian imagery, "
            "it uses fine flowing lines, pale flesh tones, and idealised graceful proportions "
            "characteristic of Botticelli's style."
        ),
    },

    # ══ Art Movements ════════════════════════════════════════════════════════
    {
        "title": "Art Movement: Impressionism",
        "artist": "Monet, Degas, Renoir, Pissarro, Morisot",
        "year": "1860s-1880s",
        "style": "Impressionism",
        "genre": "Art Movement",
        "medium": "N/A",
        "location": "France",
        "description": (
            "Impressionism is a 19th-century French art movement characterized by visible "
            "brushstrokes, open composition, emphasis on natural light and its changing qualities, "
            "ordinary subject matter, and capturing movement. Artists often worked en plein air "
            "(outdoors) to capture light impossible to reproduce in a studio. The name came from "
            "Monet's Impression, Sunrise (1872). The first independent exhibition was held in Paris "
            "in 1874. Key artists: Claude Monet, Edgar Degas, Pierre-Auguste Renoir, Camille "
            "Pissarro, Alfred Sisley, Berthe Morisot. The movement rejected academic painting rules "
            "and influenced Post-Impressionism, Fauvism, Cubism, and virtually every subsequent "
            "modern art movement."
        ),
    },
    {
        "title": "Art Movement: Post-Impressionism",
        "artist": "Van Gogh, Cezanne, Gauguin, Seurat",
        "year": "1886-1910",
        "style": "Post-Impressionism",
        "genre": "Art Movement",
        "medium": "N/A",
        "location": "France / Europe",
        "description": (
            "Post-Impressionism extended Impressionism while rejecting its limitations. Artists "
            "used vivid colours and real-life subject matter but emphasised geometric forms, "
            "distortion, and emotional or symbolic meaning more than naturalistic light. Key artists: "
            "Vincent van Gogh (emotional expression through brushwork), Paul Cezanne (geometric "
            "structure leading to Cubism), Paul Gauguin (symbolism and Polynesian subjects), "
            "Georges Seurat (Pointillism: tiny coloured dots). The term was coined by critic Roger "
            "Fry in 1910. These artists heavily influenced 20th-century modernism."
        ),
    },
    {
        "title": "Art Movement: Cubism",
        "artist": "Pablo Picasso, Georges Braque",
        "year": "1907-1922",
        "style": "Cubism",
        "genre": "Art Movement",
        "medium": "N/A",
        "location": "France",
        "description": (
            "Cubism revolutionised European painting by depicting subjects from multiple "
            "simultaneous viewpoints rather than a single perspective, breaking them into geometric "
            "forms. Pioneered by Picasso and Braque around 1907-1908. Two phases: Analytic Cubism "
            "(1907-1912) used monochromatic browns and greys with fragmented interlocking planes; "
            "Synthetic Cubism (1912-1922) introduced collage, brighter colours, and recognisable "
            "text. Influenced by African masks, Iberian sculpture, and Cezanne. The movement "
            "influenced architecture, literature, music, and design worldwide."
        ),
    },
    {
        "title": "Art Movement: Surrealism",
        "artist": "Dali, Magritte, Ernst, Miro, Kahlo",
        "year": "1920s-1950s",
        "style": "Surrealism",
        "genre": "Art Movement",
        "medium": "N/A",
        "location": "Europe",
        "description": (
            "Surrealism began in the early 1920s, formally launched by Andre Breton's 1924 "
            "Surrealist Manifesto. It aimed to unlock the unconscious mind through unexpected "
            "juxtapositions, dreamlike imagery, and non-rational thought, drawing on Freudian "
            "psychoanalysis. Two main approaches: veristic Surrealism (photorealistic dreamscapes: "
            "Dali, Magritte) and abstract Surrealism (automatic drawing/painting: Miro, Ernst). "
            "Key works: Dali's The Persistence of Memory, Magritte's The Treachery of Images, "
            "Kahlo's self-portraits. The movement influenced film, literature, fashion, and "
            "advertising throughout the 20th century."
        ),
    },
    {
        "title": "Art Movement: Renaissance",
        "artist": "Da Vinci, Michelangelo, Raphael, Botticelli",
        "year": "14th-17th century",
        "style": "Renaissance",
        "genre": "Art Movement",
        "medium": "N/A",
        "location": "Italy / Europe",
        "description": (
            "The Renaissance (Italian: Rinascimento, meaning 'rebirth') was a period of European "
            "cultural, artistic, political and scientific rebirth after the Middle Ages. Originating "
            "in 14th-century Florence, it spread throughout Europe by the 17th century. In art, "
            "it was characterized by linear perspective, naturalistic human figures based on "
            "classical antiquity, humanism, sfumato technique (Leonardo), and anatomical study. "
            "Three periods: Early Renaissance (Botticelli, Ghiberti), High Renaissance (da Vinci, "
            "Michelangelo, Raphael), Mannerism (El Greco, Pontormo). Patronage by the Medici "
            "family in Florence was central to the movement's development."
        ),
    },
    {
        "title": "Art Movement: Baroque",
        "artist": "Rembrandt, Caravaggio, Bernini, Rubens, Velazquez",
        "year": "1600-1750",
        "style": "Baroque",
        "genre": "Art Movement",
        "medium": "N/A",
        "location": "Europe",
        "description": (
            "The Baroque was a highly ornate style of art, architecture, and music that flourished "
            "in Europe from the early 17th to mid-18th century. In painting, it is characterized "
            "by dramatic use of light and dark (chiaroscuro), intense emotional expression, movement, "
            "and opulence. It was partly promoted by the Catholic Church after the Council of Trent "
            "to communicate religious themes with emotional directness. Key artists: Caravaggio "
            "(extreme chiaroscuro), Rembrandt (psychological depth), Peter Paul Rubens (Flemish "
            "Baroque), Diego Velazquez (Spanish court painter), Gian Lorenzo Bernini "
            "(sculpture/architecture)."
        ),
    },
    {
        "title": "Art Movement: Dutch Golden Age",
        "artist": "Rembrandt, Vermeer, Hals, Steen",
        "year": "1600s",
        "style": "Dutch Golden Age",
        "genre": "Art Movement",
        "medium": "N/A",
        "location": "Netherlands",
        "description": (
            "The Dutch Golden Age was a period in the 17th century when Dutch trade, science, "
            "military power, and art were among the most acclaimed in the world. The flourishing "
            "merchant class created a new art market: wealthy citizens commissioned portraits, "
            "still lifes, landscapes, and domestic interiors rather than only religious works. "
            "Key features: mastery of oil paint, tonal harmony, intimate domestic scenes. Key "
            "artists: Rembrandt van Rijn (portraiture, chiaroscuro), Johannes Vermeer (domestic "
            "interiors, light), Frans Hals (portraiture), Jan Steen (genre scenes). The Netherlands "
            "produced thousands of painters during this period, making art accessible to the middle "
            "class for the first time."
        ),
    },
    {
        "title": "Art Movement: Abstract Expressionism",
        "artist": "Pollock, de Kooning, Rothko, Krasner",
        "year": "1940s-1950s",
        "style": "Abstract Expressionism",
        "genre": "Art Movement",
        "medium": "N/A",
        "location": "USA (New York)",
        "description": (
            "Abstract Expressionism was the first major American art movement to achieve "
            "international influence, emerging in New York in the 1940s. It was characterized by "
            "large-scale, non-representational paintings that emphasized spontaneous, automatic, "
            "or subconscious creation. Two main tendencies: Action Painting (gestural brushwork: "
            "Jackson Pollock's drip technique, Willem de Kooning) and Colour Field Painting (large "
            "areas of flat colour: Mark Rothko, Barnett Newman). Key works: Pollock's No. 5, 1948; "
            "Rothko's Seagram Murals. The movement shifted the art world's centre from Paris to "
            "New York City."
        ),
    },
]

WIKIPEDIA_TOPICS = [
    "Renaissance art",
    "Baroque painting",
    "Abstract expressionism",
    "Pop art",
    "Andy Warhol",
    "Jackson Pollock",
    "Henri Matisse",
    "Paul Cezanne",
    "Raphael (painter)",
    "Georges Seurat",
    "Paul Gauguin",
    "Caravaggio",
]
