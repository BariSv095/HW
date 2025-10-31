import unittest
# Create a function that returns a priority of ticket: "low"| "normal"| "high"
# conditions:
# if is_vip = True -> "normal" but with "urgent"|"asap"|"down" -> "high"
# if is_vip = False -> "low" but with "urgent"|"down" -> high      ***with "refund"| "return" -> "normal"
#if attachments >=3 and "invoice" increase priority by 1
def classify_priority(subject: str, is_vip: bool) -> str:

   words_high = ("urgent", "down", "asap")
   words_normal = ("return", "refund")
   subject_lower = subject.lower()
   priority = "low"

   if any (word in subject_lower for word in words_high):
      priority = "high"

   elif any (word in subject_lower for word in words_normal):
         priority = "normal"

   if is_vip and priority == "low":
         priority = "normal"

   return priority


print(classify_priority("URGENT: SYSTEM IS DOWN", True))
print(classify_priority("Refund requested", False))
print(classify_priority("URGENT: SYSTEM IS DOWN", False))
print(classify_priority("Refund requested", True))
print(classify_priority("new ticket to fix", False))
print(classify_priority("attention, funds have been returned", False))


class TestPriority(unittest.TestCase):

   def test_high_priority(self):
      self.assertEqual(classify_priority("URGENT: SYSTEM IS DOWN", True), "high")
      self.assertEqual(classify_priority("asap fix: SYSTEM IS DOWN", False), "high")

   def test_normal_priority(self):
      self.assertEqual(classify_priority("hello", True), "normal")
      self.assertEqual(classify_priority("SYSTEM IS not working", True ), "normal")
      self.assertEqual(classify_priority("", True), "normal")
      self.assertEqual(classify_priority("customer requested a refund", False), "normal")
      self.assertEqual(classify_priority("attention, funds have been returned", False), "normal")


   def test_low_priority(self):
      self.assertEqual(classify_priority("", False), "low")
      self.assertEqual(classify_priority("123testL", False), "low")














