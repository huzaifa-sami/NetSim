
def segment_message(message, segment_size):
    """
    Divide a message into smaller byte segments.
    """

    if segment_size <= 0:
        raise ValueError("Segment size must be greater than zero.")

    data = message.encode("utf-8")

    segments = []

    for i in range(0, len(data), segment_size):
        segment = data[i:i + segment_size]
        segments.append(segment)

    return segments


def reassemble_segments(segments):
    """
    Combine received segments into the original message.
    """

    data = b"".join(segments)

    return data.decode("utf-8")
