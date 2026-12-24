"""Run from the skill's folder: python3 -m unittest discover tests"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / 'scripts'))
from check import compare, copied, language, lint  # noqa: E402

CLAUDE = ('When a file changes while a build is running, the watcher ignores it, and the terminal still says Done, '
          "so you're left staring at output that is one save behind.")
PERSON = """Fixes #212. Exports now keep the filters you had on.

The filename didn't include the date either, so I added that too.

- `exportRows` takes the active query instead of reading the table again.
- Empty exports still download a file with the header row, since the import page needs one. I haven't tested files over 50 MB.
"""


def names(text, level=None, lang=None):
    return [n for _, l, n, _, _ in lint(text, lang) if level in (None, l)]


class Lint(unittest.TestCase):
    def test_a_payoff_welded_to_a_fact(self):
        hit = [ex for _, _, n, ex, _ in lint(CLAUDE) if n == 'welded payoff']
        self.assertEqual(hit, ["and the terminal still says Done, so you're left staring at output that is one save behind"])

    def test_a_plain_description_has_nothing_to_fix(self):
        self.assertEqual(names(PERSON, 'fix'), [])

    def test_language(self):
        self.assertEqual(language(PERSON), 'en')
        self.assertEqual(language('Las páginas con capas piden confirmación antes de que las borres.'), 'es')

    def test_english_habits(self):
        for text, name in [
            ("It's not a formatter. It's a workflow.", 'invented rival'),
            ("Cooking isn't a list, it's a race between three pans.", 'invented rival'),
            ('It is noisy because it all looks the same, not because there is a lot of it.', 'invented rival'),
            ('Leap years are where this kind of bug comes back.', 'staged verb'),
            ('The page reads less like a form and more like a letter.', 'invented rival'),
            ('The part that matters is the cache.', 'ranking your own text'),
            ('It retries twice, which means the job finishes.', 'consequence tail'),
            ('Exports are faster, highlighting the new cache.', '-ing tail'),
            ('The page serves as a dashboard for the team.', 'dodging is and has'),
            ('The export stopped; the import didn’t.', 'cut-off reversal'),
            ('The build is slow — it always was.', 'dash'),
            ('So how does it fail? By not finishing the job.', 'question'),
        ]:
            with self.subTest(text):
                self.assertIn(name, names(text, lang='en'))

    def test_spanish_habits(self):
        for text, name in [
            ('El enlace caduca en una hora, así que quien llegue tarde se queda fuera.', 'moraleja soldada'),
            ('No se trata solo de velocidad, sino de confianza.', 'rival inventado'),
            ('No es un problema visual, es un problema de memoria.', 'rival inventado'),
            ('Al final, el mejor formulario es el que ya está relleno.', 'moraleja final'),
            ('Y ahí es donde entra el editor.', 'nota a tu texto'),
            ('El archivo fue creado por el servidor.', 'pasiva con ser'),
            ('Guarda los cambios, permitiendo exportarlos.', 'gerundio de cola'),
            ('Lo que cambia es el orden.', 'foco partido'),
            ('Todo sigue en tu Mac, sin publicar.', '«sin» al cerrar'),
        ]:
            with self.subTest(text):
                self.assertIn(name, names(text, lang='es'))

    def test_shapes_of_the_whole_text(self):
        self.assertIn('drum', names('One build. One GPU. The test took four hours to finish on that machine.', lang='en'))
        self.assertIn('same opening', names('We read the log. We read the config file too. We restarted the worker.', lang='en'))
        self.assertIn('verdict heading', names('# The default, which was wrong\n\nThe default is now off.', lang='en'))
        self.assertIn('one joint for everything', names('It failed, so I ran it again. It passed, so I closed the tab.', lang='en'))

    def test_protected_text_is_left_alone(self):
        for text in ['```\nit really just works — honestly\n```', 'Run `simply --robust` now.', 'They wrote "it just works" in the issue.',
                     '> It is crucial — truly.', 'See https://example.com/robust-delve for the log.', '---\ntitle: a robust plan\n---\nThe plan.']:
            with self.subTest(text):
                self.assertEqual(names(text, 'fix', 'en'), [])

    def test_line_numbers(self):
        self.assertEqual([n for n, *_ in lint('One line here.\n\nThe tool is\nrobust today.', 'en') if n], [4])


class Facts(unittest.TestCase):
    def test_lost_and_new(self):
        out = '\n'.join(compare('It takes about 14 minutes on macOS with `bun test`.', 'It takes 12 minutes with `bun test`.'))
        for line in ('numbers  lost: 14', 'numbers  new: 12', 'names  lost: macOS', 'limits  lost: about'):
            self.assertIn(line, out)

    def test_same_facts(self):
        self.assertEqual(compare(PERSON, PERSON), [])

    def test_words_taken_from_the_draft(self):
        draft = 'The first run takes about a minute because it downloads every open thread, and `one two three four five six seven` is code.'
        self.assertEqual(copied(draft, 'It is slow at first. The first run takes about a minute because of the download.'),
                         ['The first run takes about a minute because'])
        self.assertEqual(copied(draft, 'Expect a minute the first time. `one two three four five six seven` is code.'), [])

    def test_a_dropped_not(self):
        self.assertEqual(compare('The export does not run on Linux.', 'The export does run on Linux.'), ['negations  1 before, 0 after'])


if __name__ == '__main__':
    unittest.main()
