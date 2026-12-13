"""Tests sans modèle installé et sans requête réseau."""

import io
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import MagicMock, patch
from urllib.error import HTTPError, URLError

import diagnostic
from ia_locale import ADRESSE_OLLAMA, ErreurIALocale, expliquer_diagnostic


class TestIALocale(unittest.TestCase):
    def appeler_avec(self, contenu):
        connexion = MagicMock()
        connexion.open.return_value.__enter__.return_value.read.return_value = contenu
        with patch("ia_locale.build_opener", return_value=connexion):
            resultat = expliquer_diagnostic("XProtect : composant repéré")
        return resultat, connexion

    def test_requete_locale_et_donnees_selectionnees(self):
        connexion = MagicMock()
        connexion.open.return_value.__enter__.return_value.read.return_value = json.dumps(
            {"response": "  Faits observés.  ", "done": True, "done_reason": "stop"}
        ).encode()
        with patch("ia_locale.build_opener", return_value=connexion):
            texte = expliquer_diagnostic(
                "XProtect : composant repéré\nEmplacement : /prive\nDate du contrôle : privee"
            )
        self.assertEqual(texte, "Faits observés.")
        requete = connexion.open.call_args.args[0]
        self.assertEqual(requete.full_url, ADRESSE_OLLAMA)
        self.assertEqual(requete.get_method(), "POST")
        donnees = json.loads(requete.data)
        self.assertEqual(donnees["model"], "gemma3:4b")
        self.assertFalse(donnees["stream"])
        self.assertNotIn("/prive", donnees["prompt"])
        self.assertNotIn("privee", donnees["prompt"])

    def test_modele_non_autorise_sans_connexion(self):
        with patch("ia_locale.build_opener") as connexion:
            with self.assertRaises(ErreurIALocale):
                expliquer_diagnostic("test", modele="modele-cloud")
            connexion.assert_not_called()

    def test_reponses_inexploitables(self):
        cas = [
            b"illisible", b"[]", b'{"error":"probleme"}',
            b'{"done":false,"response":"partiel"}',
            b'{"done":true,"done_reason":"length","response":"tronque"}',
            b'{"done":true,"response":"  "}',
            b'{"done":true,"response":12}', b"x" * 1_000_001,
        ]
        for contenu in cas:
            with self.subTest(contenu=contenu[:80]):
                with self.assertRaises(ErreurIALocale):
                    self.appeler_avec(contenu)

    def test_erreurs_connexion(self):
        cas = [
            (HTTPError(ADRESSE_OLLAMA, 404, "Absent", {}, None), "ollama pull"),
            (HTTPError(ADRESSE_OLLAMA, 500, "Erreur", {}, None), "HTTP 500"),
            (URLError("refus"), "inaccessible"),
            (TimeoutError(), "inaccessible"),
        ]
        for erreur, message in cas:
            with self.subTest(erreur=type(erreur).__name__):
                connexion = MagicMock()
                connexion.open.side_effect = erreur
                with patch("ia_locale.build_opener", return_value=connexion):
                    with self.assertRaisesRegex(ErreurIALocale, message):
                        expliquer_diagnostic("test")

    def test_pas_dappel_ia_par_defaut(self):
        with patch("sys.argv", ["diagnostic.py"]), patch("diagnostic.expliquer_diagnostic") as appel, redirect_stdout(io.StringIO()):
            self.assertEqual(diagnostic.main(), 0)
            appel.assert_not_called()

    def test_echec_ia_sans_faux_rapport(self):
        with patch("sys.argv", ["diagnostic.py", "--expliquer-ia"]), patch("diagnostic.expliquer_diagnostic", side_effect=ErreurIALocale("indisponible")), patch("diagnostic.enregistrer_rapport") as sauvegarde, redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            self.assertEqual(diagnostic.main(), 1)
            sauvegarde.assert_not_called()

    def test_explication_sauvegardee_avec_les_observations(self):
        with patch("sys.argv", ["diagnostic.py", "--expliquer-ia"]), patch("diagnostic.expliquer_diagnostic", return_value="Explication de test"), patch("diagnostic.enregistrer_rapport") as sauvegarde, redirect_stdout(io.StringIO()):
            self.assertEqual(diagnostic.main(), 0)
        texte = sauvegarde.call_args.args[0]
        self.assertIn("Explication de test", texte)
        self.assertIn("Diagnostic du Mac", texte)
        self.assertIn("à vérifier", texte)
        self.assertEqual(sauvegarde.call_args.kwargs["prefixe"], "explication-ia")


if __name__ == "__main__":
    unittest.main()
