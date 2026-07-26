# Symmetry in prime numbers

+date 2022-10-01

+tags Prime numbers | Symmetry

+frontpage ![](../media/gap_primes.png)

+caption Consecutive gap numbers plotted as pair of coordinates

Looking for symmetry in prime numbers does not necessarily mean "looking for symmetry IN prime numbers". Symmetry is found <em>between</em> them.

A hint of symmetry is displayed by the distance between them (the gap numbers)

Plotting consecutive gap numbers as a pair of coordinates reveals a symmetrical property:
<blockquote> A prime number is symmetrically surrounded by two other prime numbers only if their distance is a multiple of 6</blockquote>

<pre> &forall;(p, p+k, p + 2k), k=2&times;3&times;m, where m&isin;S={1/3,1,2,3,...,N}</pre>

Alternatively (preferred version):
<blockquote> 
if a < b < c are 3 consecutive primes, with a > 3,
<pre>a - 2b + c = 0</pre> is true iff <pre>b-a = c-b = 6n</pre> with n &isin; &Nopf;.
</blockquote>
<br>
In words: the sum of the two extreme terms minus twice the middle term equals zero iff their (equal) gap number is a multiple of 6. (excluding the first triple 3,5,7)
<br>
<hr>
<br>
Here are some examples (consecutive):

47, 53, 59
151, 157, 163
167, 173, 179
251, 257, 263
257, 263, 269
367, 373, 379
557, 563, 569

<br/>

 This integer sequence is present in the On-line Encyclopedia of Integers Sequences: <a href="https://oeis.org/A128940">A128940</a>