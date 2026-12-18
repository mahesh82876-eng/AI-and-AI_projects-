
class TextTools:

    def get_word_count(self, text):
        return len(text.split())

    def get_character_count(self, text):
        return len(text)

    def get_average_word_length(self, text):
        words = text.split()

        if not words:
            return 0

        return sum(len(word) for word in words) / len(words)
