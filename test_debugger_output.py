import unittest

from app import AssemblyWorkbench


class MemoryText:
    def __init__(self) -> None:
        self.value = ""
        self.state = ""

    def configure(self, **options: str) -> None:
        self.state = options.get("state", self.state)

    def delete(self, _start: str, _end: str) -> None:
        self.value = ""

    def insert(self, _index: str, value: str) -> None:
        self.value += value


class MemoryVariable:
    def __init__(self, value: str) -> None:
        self.value = value

    def get(self) -> str:
        return self.value


class StatusLabel:
    def __init__(self, text: str) -> None:
        self.text = text

    def configure(self, **options: str) -> None:
        self.text = options.get("text", self.text)


class MemoryDisplayTests(unittest.TestCase):
    def test_word_formats_keep_trailing_bytes_visible(self) -> None:
        contents = "00112233445566778899aabbccddeeffaa"
        for mode in ("32-bit", "64-bit"):
            with self.subTest(mode=mode):
                workbench = AssemblyWorkbench.__new__(AssemblyWorkbench)
                workbench.stack = MemoryText()

                returned = workbench._show_memory(
                    [{"begin": "0x1000", "contents": contents}], mode, 17
                )

                self.assertEqual(returned, 17)
                self.assertIn("17 bytes", workbench.stack.value)
                self.assertIn("0x0000000000001000", workbench.stack.value)
                self.assertIn("0x0000000000001010", workbench.stack.value)
                self.assertIn("tail=aa", workbench.stack.value)

    def test_partial_memory_reads_report_the_actual_byte_count(self) -> None:
        workbench = AssemblyWorkbench.__new__(AssemblyWorkbench)
        workbench.stack = MemoryText()

        workbench._show_memory(
            [{"begin": "0x1000", "contents": "00112233445566778899aabbccddeeffaa"}],
            "Bytes",
            18,
        )

        self.assertIn("17 of 18 bytes", workbench.stack.value)

    def test_partial_stack_reads_report_words_and_show_trailing_bytes(self) -> None:
        workbench = AssemblyWorkbench.__new__(AssemblyWorkbench)
        workbench.stack_view = MemoryText()

        workbench._show_stack(
            [{"begin": "0x1000", "contents": "001122334455667788"}]
        )

        self.assertIn(
            "2 of 32 32-bit words (9 of 128 bytes)", workbench.stack_view.value
        )
        self.assertIn("tail=88", workbench.stack_view.value)

    def test_automatic_memory_refresh_keeps_debugger_status(self) -> None:
        workbench = AssemblyWorkbench.__new__(AssemblyWorkbench)
        workbench.memory_address = MemoryVariable("$sp")
        workbench.memory_read_size = MemoryVariable("128")
        workbench.memory_format = MemoryVariable("Bytes")
        workbench.stack = MemoryText()
        workbench.status = StatusLabel("Paused after instruction")
        workbench.gdb = object()
        sent = []
        workbench._send_gdb = lambda command, action=None: sent.append(
            (command, action)
        ) or "1"

        workbench._read_memory(automatic=True)

        self.assertEqual(workbench.status.text, "Paused after instruction")
        self.assertTrue(sent[0][1][4])


if __name__ == "__main__":
    unittest.main()
