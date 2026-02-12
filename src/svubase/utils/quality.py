def clamp(x, lo=0.0, hi=1.0):
    return max(lo, min(hi, x))


def visual_quality(blur, edge_density, motion):
    blur_norm = clamp(1.0 - min(blur / 200.0, 1.0))
    edge_norm = clamp(edge_density * 10)
    motion_norm = clamp(1.0 - motion)
    return round((blur_norm + edge_norm + motion_norm) / 3, 3)


def audio_quality(audio_ratio, silence_ratio):
    return round(clamp(audio_ratio * (1.0 - silence_ratio)), 3)
