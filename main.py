import tiktoken


def main():
    encoding = tiktoken.encoding_for_model("gpt-4o")
    text = "Hello, world! This is a tokenization example."
    tokens = encoding.encode(text)

    print(f"Text:       {text}")
    print(f"Token IDs:  {tokens}")
    print(f"Token count: {len(tokens)}")
    print(f"Decoded:    {encoding.decode(tokens)}")


if __name__ == "__main__":
    main()
