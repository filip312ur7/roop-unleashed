from roop.core import Core
import numpy as np

class Frame_StyleGANRefiner(Core):
    type = "frame_refiner"

    @staticmethod
    def name():
        return "StyleGAN Refiner (stub)"

    @staticmethod
    def description():
        return "Placeholder stage for StyleGAN refinement"

    def process(self, frame, faces):
        return frame

