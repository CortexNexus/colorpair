from colorpair import ColorPairSpace

if __name__ == "__main__":
    space = ColorPairSpace.from_bits(23)
    sample_indices = [
        0, 1, 2, 3, 7, 15, 42, 128, 512, 1024,
        2048, 7000, 8000, 16384, 65536, 262144,
        1_048_576, 4_194_304, 8_388_607,
    ]
    path = space.show_pairs(sample_indices)
    if path:
        print("Generated:", path)