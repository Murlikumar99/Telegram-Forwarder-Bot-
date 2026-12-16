import json
import os
from datetime import datetime
from types import SimpleNamespace


class _LocalCollection:
    """Async JSON-backed drop-in replacement for Motor collections when MONGO_DB is unset."""

    def __init__(self, name: str, base_dir: str = "local_db"):
        self.name = name
        self.base_dir = base_dir
        self.path = os.path.join(base_dir, f"{name}.json")
        os.makedirs(base_dir, exist_ok=True)

    @staticmethod
    def _encode(obj):
        if isinstance(obj, datetime):
            return {"__datetime__": obj.isoformat()}
        if isinstance(obj, dict):
            return {k: _LocalCollection._encode(v) for k, v in obj.items()}
        if isinstance(obj, list):
            return [_LocalCollection._encode(v) for v in obj]
        return obj

    @staticmethod
    def _decode(obj):
        if isinstance(obj, dict):
            if "__datetime__" in obj and len(obj) == 1:
                return datetime.fromisoformat(obj["__datetime__"])
            return {k: _LocalCollection._decode(v) for k, v in obj.items()}
        if isinstance(obj, list):
            return [_LocalCollection._decode(v) for v in obj]
        return obj

    def _load(self) -> list:
        if not os.path.exists(self.path):
            return []
        try:
            with open(self.path, "r", encoding="utf-8") as f:
                return self._decode(json.load(f))
        except Exception:
            return []

    def _save(self, docs: list) -> None:
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(self._encode(docs), f, indent=2)

    @staticmethod
    def _matches(doc: dict, query: dict) -> bool:
        return all(doc.get(k) == v for k, v in query.items())

    async def find_one(self, query: dict):
        for doc in self._load():
            if self._matches(doc, query):
                return doc
        return None

    async def update_one(self, query: dict, update: dict, upsert: bool = False):
        docs = self._load()
        modified = 0
        for doc in docs:
            if self._matches(doc, query):
                if "$set" in update:
                    doc.update(update["$set"])
                if "$unset" in update:
                    for key in update["$unset"]:
                        if key in doc:
                            del doc[key]
                            modified = 1
                if "$set" in update:
                    modified = 1
                self._save(docs)
                return SimpleNamespace(modified_count=modified)

        if upsert:
            new_doc = dict(query)
            if "$set" in update:
                new_doc.update(update["$set"])
            docs.append(new_doc)
            self._save(docs)
            return SimpleNamespace(modified_count=1)

        return SimpleNamespace(modified_count=0)

    async def delete_one(self, query: dict):
        docs = self._load()
        for idx, doc in enumerate(docs):
            if self._matches(doc, query):
                docs.pop(idx)
                self._save(docs)
                return SimpleNamespace(deleted_count=1)
        return SimpleNamespace(deleted_count=0)

    async def create_index(self, *args, **kwargs):
        return None
