"""Test of reference/resume.py (needs the environment of reference/requirements.txt).  Usage: python tests/test_resume.py

A small model without random steps is trained once without and once with an interruption after each possible epoch. Curves, stopping
epoch, final weights and best checkpoint must be equal.
"""
import csv
import os
import sys
import tempfile

import keras
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "reference"))
from resume import Resume  # noqa: E402

EPOCHS, PATIENCE = 30, 3
g = np.random.default_rng(0)
X, V = g.normal(size=(256, 5)).astype("float32"), g.normal(size=(256, 5)).astype("float32")
Y, W = ((A[:, 0] + g.normal(size=256) > 0).astype("float32") for A in (X, V))


class Stop(keras.callbacks.Callback):
    def __init__(self, after):
        super().__init__()
        self.after = after

    def on_train_batch_begin(self, batch, logs=None):
        if self.after is not None and self.epoch == self.after and batch == 3:
            raise KeyboardInterrupt

    def on_epoch_begin(self, epoch, logs=None):
        self.epoch = epoch


def fit(stop_after=None):
    keras.utils.set_random_seed(1)
    model = keras.Sequential([keras.Input((5,)), keras.layers.Dense(64, "relu"), keras.layers.Dense(1, "sigmoid")])
    rate = keras.optimizers.schedules.CosineDecay(0.02, 200, 0.1)
    model.compile(keras.optimizers.AdamW(rate, weight_decay=1e-4), "binary_crossentropy")
    if not os.path.exists("state.json") and os.path.exists("best.keras"):
        os.remove("best.keras")
    early = keras.callbacks.EarlyStopping(monitor="val_loss", patience=PATIENCE, restore_best_weights=True)
    best = keras.callbacks.ModelCheckpoint("best.keras", monitor="val_loss", mode="min", save_best_only=True)
    state = Resume(early, best, EPOCHS)
    state.restore(model)
    model.fit(X, Y, batch_size=32, epochs=EPOCHS, initial_epoch=state.first_epoch, validation_data=(V, W), shuffle=False, verbose=0,
              callbacks=[early, best, keras.callbacks.CSVLogger("curves.csv", append=True), state, Stop(stop_after)])
    with open("curves.csv", newline="") as f:
        curve = {int(r["epoch"]): (float(r["loss"]), float(r["val_loss"])) for r in csv.DictReader(f)}
    return curve, model.get_weights(), keras.models.load_model("best.keras").get_weights()


def run(stop_after):
    with tempfile.TemporaryDirectory() as d:
        os.chdir(d)
        try:
            if stop_after is not None:
                try:
                    fit(stop_after)
                    raise AssertionError("not interrupted")
                except KeyboardInterrupt:
                    pass
            return fit()
        finally:
            os.chdir("/")


full = run(None)
n = len(full[0])
assert PATIENCE < n < EPOCHS, f"early stopping did not act ({n} epochs)"
for k in range(1, n):
    curve, last, best = run(k)
    assert curve == full[0], f"interrupted in epoch {k + 1}: curves differ"
    for a, b in ((last, full[1]), (best, full[2])):
        assert all(np.array_equal(x, y) for x, y in zip(a, b)), f"interrupted in epoch {k + 1}: weights differ"
print(f"ok: {n} epochs, {n - 1} interruptions, identical results")
