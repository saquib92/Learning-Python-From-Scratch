def slugify(text):
    """Create a URL-friendly slug without importing ``re``."""
    slug = []
    previous_was_separator = False

    for character in text:
        # ``isascii`` keeps this equivalent to the original a-z, A-Z, 0-9 rule.
        if character.isascii() and character.isalnum():
            slug.append(character.lower())
            previous_was_separator = False
        elif slug and not previous_was_separator:
            # Turn each run of spaces/special characters into one hyphen.
            slug.append("-")
            previous_was_separator = True

    return "".join(slug).rstrip("-")


# Test cases
test_cases = [
    "hey you are good",
    "Hey You Are Good!",
    "hello @ world # test",
    "Flutter & Dart Developer",
    "hello___world",
    "This is a test!!!",
    "   spaces   everywhere   ",
    "Python@2026 Developer",
    "hello.world.com",
    "C++ Developer",
    "AI/ML Engineer",
    "Hello---World",
    "100% Awesome Product",
]


# Run tests
for text in test_cases:
    result = slugify(text)
    print(f"{text!r}  →  {result!r}")
