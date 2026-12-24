"""Added to the public fit() by run_tflat.py: a log of each epoch, and the state needed to continue after an interruption.

At the end of each epoch the weights, the optimizer state, and the memory of the early stopping and of the best checkpoint are saved.
Nothing in the training itself is changed. A continued run is not bit-identical to an uninterrupted one, because the events are
shuffled with a new random state.
"""
import json
import math
import os

import keras

STATE, WEIGHTS = "state.json", "state-{}.weights.h5"


class Resume(keras.callbacks.Callback):
    def __init__(self, early, best, epochs):
        super().__init__()
        self.early, self.best, self.epochs, self.state = early, best, epochs, None
        if os.path.exists(STATE):
            with open(STATE) as f:
                self.state = json.load(f)

    @property
    def first_epoch(self):
        return self.state["done"] if self.state else 0

    def restore(self, model):
        """Weights, optimizer state and step counter."""
        if self.state:
            model.optimizer.build(model.trainable_variables)
            model.load_weights(WEIGHTS.format(self.state["done"]))
            if int(model.optimizer.iterations) != self.state["iterations"]:
                raise RuntimeError("the saved optimizer state was not restored")
            print(f"continuing after epoch {self.state['done']}, step {self.state['iterations']}", flush=True)

    def on_train_begin(self, logs=None):
        # runs after EarlyStopping.on_train_begin, which clears its memory
        if self.state:
            s = self.state
            self.early.wait, self.early.best, self.early.best_epoch = s["wait"], s["best"], s["best_epoch"]
            self.early.best_weights = keras.models.load_model(self.best.filepath).get_weights()
            self.best.best = s["best"]

    def on_epoch_end(self, epoch, logs=None):
        if not math.isfinite(logs["val_loss"]):
            raise RuntimeError("the validation loss is not finite")
        done = epoch + 1
        self.model.save_weights(WEIGHTS.format(done))
        s = {"done": done, "iterations": int(self.model.optimizer.iterations), "wait": self.early.wait, "best": float(self.early.best),
             "best_epoch": self.early.best_epoch, "finished": bool(self.model.stop_training) or done >= self.epochs}
        with open(STATE + ".new", "w") as f:
            json.dump(s, f)
        os.replace(STATE + ".new", STATE)
        if os.path.exists(WEIGHTS.format(epoch)):
            os.remove(WEIGHTS.format(epoch))
