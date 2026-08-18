
import json
from pathlib import Path


class CharTokenizer:
    def __init__(self):
        self.char_to_id = {}
        self.id_to_char = {}

    def fit(self, text: str):
        chars = sorted(set(text))
        self.char_to_id = {ch: i for i, ch in enumerate(chars)}
        self.id_to_char = {i: ch for ch, i in self.char_to_id.items()}

    @property
    def vocab_size(self):
        return len(self.char_to_id)

    def encode(self, text: str):
        return [self.char_to_id[ch] for ch in text if ch in self.char_to_id]

    def decode(self, token_ids):
        return "".join(self.id_to_char[int(i)] for i in token_ids)

    def save(self, path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        payload = {"char_to_id": self.char_to_id}
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2))

    @classmethod
    def load(cls, path):
        payload = json.loads(Path(path).read_text())
        tokenizer = cls()
        tokenizer.char_to_id = {
            ch: int(idx)
            for ch, idx in payload["char_to_id"].items()
        }
        tokenizer.id_to_char = {
            idx: ch
            for ch, idx in tokenizer.char_to_id.items()
        }
        return tokenizer
