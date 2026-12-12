from langchain_core.tools import tool

@tool
def word_count(text:str)->int:
   """
     count word in text
     check text
     input: text string/output:word count
   """
   return len(text.split())


print("name",word_count.name)
print("description",word_count.description)
print("attribution",word_count.args)
print(word_count.invoke("Rieman hypothesis"
   ":• The Riemann Zeta Function. Initially defined for complex numbers s with a real part greater than 1 as the infinite series "
  " \(\zeta(s) = \sum_{n=1}^{\infty} \frac{1}{n^s}\), the function can be extended across the entire complex plane"
   "  through analytic continuation."
))