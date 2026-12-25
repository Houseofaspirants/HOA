=== 01-number-system
papers: Divisibility & Remainders; Numbers & Divisibility
lead: Divisibility, factors, unit digits and remainders: the four ideas behind almost every question here.
answer: Number system questions test how whole numbers behave: which numbers divide them, how many factors they have, what digit a big power ends in and what remainder it leaves. Learn the divisibility rules, prime factorisation and the four-step power cycle, and most questions need no long division at all.
## Start with prime factors
Three question types that look different all begin with the same step: write the number as a product of primes. Take 756 = 2² × 3³ × 7. To make it a perfect square every power must be even, so multiply by one more 3 and one more 7. The answer is 21, and 756 × 21 = 15876 = 126².
Counting factors uses the same line. For 360 = 2³ × 3² × 5, add one to each power and multiply: 4 × 3 × 2 = 24 factors. Only the even powers give square factors, so 360 has just four of them: 1, 4, 9 and 36.
## Divisibility rules worth knowing cold
| Divisor | Check | Where people slip |
| 4 and 8 | Last two digits; last three digits | Using the digit sum, which works only for 3 and 9 |
| 6 | Even, and digit sum divisible by 3 | Checking only one of the two |
| 11 | Difference of the two alternate digit sums is 0 or a multiple of 11 | Forgetting that 11 or 22 also passes |
| 72 | Divisible by both 8 and 9 | Splitting it as 6 × 12, which are not co-prime |
Suppose 4x32y must be divisible by 72. The last three digits 32y give y = 0 or 8. The digit sum 9 + x + y must be a multiple of 9, so with y = 0, x is 0 or 9; with y = 8, x is 1. The greatest x + y is 9.
## Unit digits and remainders of large powers
Last digits of 2, 3, 7 and 8 repeat every four powers. For 7⁸³, divide 83 by 4; the remainder is 3, and the third digit in the cycle 7, 9, 3, 1 is 3. Remainders cycle too: 2³ leaves 1 on division by 7, so 2¹⁰⁰ behaves like 2¹ and leaves 2.
- 0, 1, 5 and 6 keep their own last digit at every power.
- 1 is neither prime nor composite, and 2 is the only even prime.
- Two composite numbers can still be co-prime, as 8 and 15 are.
q: How do I find the smallest number that makes another number a perfect square?
a: Write the number as prime factors, pick every prime with an odd power, and multiply those primes together. For 756 = 2² × 3³ × 7 that is 3 × 7 = 21.
q: Is zero divided by a number allowed, and is a number divisible by zero?
a: Zero divided by any non-zero number is 0, so 0 is divisible by every such number. Division by zero has no meaning.
q: What is the quickest test for a prime number up to 200?
a: Divide only by 2, 3, 5, 7, 11 and 13. If none of them divides a number below 289 except itself, the number is prime, because the next prime is 17 and 17² is 289.

=== 02-hcf-and-lcm-of-numbers
papers: HCF & LCM
lead: Bells, bottles, tiles and remainders. First decide whether the question wants the HCF or the LCM.
answer: HCF is the largest number that divides all the given numbers; LCM is the smallest number that all of them divide. Questions about cutting, sharing or measuring need the HCF. Questions about things happening together again need the LCM. For two numbers only, HCF × LCM equals their product.
## Which one does the question want?
| The question says | Use | Then |
| Largest bottle, longest tape, greatest number that divides | HCF | Divide each quantity by it if a count is asked |
| Bells ring together, runners meet, least number divisible by | LCM | Add the common remainder if one is given |
| Greatest divisor leaving remainders r₁, r₂ | HCF | Subtract each remainder first |
| Greatest divisor leaving the same unknown remainder | HCF | Use the differences of the numbers |
## The remainder questions, solved
Which greatest number leaves the same remainder with 125, 173 and 245? The remainder is not given, so remove it by subtracting: 173 − 125 = 48, 245 − 173 = 72. HCF of 48 and 72 is 24. Check: all three leave 5.
The largest three-digit number leaving 4 on division by 12, 15 and 20? The LCM is 60, the largest multiple below 1000 is 960, and 960 + 4 = 964.
## Bells and the “including now” trap
Bells at 12, 18 and 30 seconds ring together every 180 seconds. In the next 30 minutes that is 1800 ÷ 180 = 10 more times. If the question counts the first ring as well, the answer is 11. Read that one phrase twice; both numbers are usually among the options.
## Ratio, HCF and LCM together
If two numbers are in the ratio 5 : 8, call them 5h and 8h, where h is their HCF. Their LCM is then 40h. An LCM of 360 gives h = 9, so the numbers are 45 and 72. This only works when the ratio is in its lowest terms.
For fractions, HCF = HCF of numerators ÷ LCM of denominators, and LCM = LCM of numerators ÷ HCF of denominators. So 4/9 and 8/15 have HCF 4/45 and LCM 8/3.
q: Does HCF × LCM = product work for three numbers?
a: Not in general. It is safe only for two numbers. Take 2, 4 and 8: HCF is 2 and LCM is 8, which gives 16, but their product is 64.
q: Can the LCM of two numbers be smaller than one of them?
a: No. The LCM is a multiple of both, so it is at least as large as the larger number. It equals the larger number when the smaller one divides it.
q: How do I find the HCF of decimals?
a: Give all of them the same number of decimal places, find the HCF as if they were whole numbers, and put the decimal point back. For 1.2 and 1.8 the HCF of 12 and 18 is 6, so the answer is 0.6.

=== 03-decimal-fractions
papers: Decimals & Fractions
lead: Place value, comparing fractions and turning repeating decimals into fractions, without losing the decimal point.
answer: A decimal fraction has a denominator of 10, 100, 1000 and so on. Exam questions ask for place value, ordering of close values, products where only the decimal point changes, and recurring decimals written as fractions. Fix the number of decimal places first; the arithmetic after that is ordinary whole-number work.
## Fractions you should not have to divide out
| Fraction | Decimal | Percent |
| 1/8 | 0.125 | 12.5% |
| 3/8 | 0.375 | 37.5% |
| 1/6 | 0.1666… | 16⅔% |
| 5/8 | 0.625 | 62.5% |
| 1/11 | 0.0909… | 9 1/11% |
| 7/20 | 0.35 | 35% |
With these ready, “which is closest to 0.63” becomes a glance: 5/8 is 0.625, away by only 0.005.
## Moving the point correctly
Multiplying: ignore the points, multiply, then count the places. 0.034 × 1.2 uses 34 × 12 = 408, and 3 + 1 = 4 places give 0.0408.
Dividing: shift both numbers until the divisor is whole. 4.8 ÷ 0.06 is the same as 480 ÷ 6 = 80. Dividing by a number less than 1 must make the answer bigger, which is a free check on every such option.
## Recurring decimals in two lines
All digits repeat: put the block over the same number of nines, so 0.454545… = 45/99 = 5/11.
Some digits do not repeat: subtract the non-repeating part and use nines followed by zeros. For 0.1666…, (16 − 1)/90 = 15/90 = 1/6. The number of nines equals the repeating digits; the number of zeros equals the non-repeating digits after the point.
## Comparing values that look alike
0.8 is greater than 0.79 even though 79 looks bigger than 8. Write equal places, 0.80 and 0.79, before you compare. For two fractions, cross-multiply: 7/11 against 9/14 gives 98 against 99, so 9/14 is slightly greater.
A discount of 17.5% leaves 82.5%, so the multiplier is 0.825 and not 0.175. The questions about bills and marked prices depend on that step.
q: How do I convert a repeating decimal such as 0.727272… into a fraction?
a: Two digits repeat, so write them over 99: 72/99, which reduces to 8/11.
q: Does adding zeros at the end change a decimal?
a: No. 0.5, 0.50 and 0.500 are equal. Adding zeros straight after the decimal point does change it: 0.05 is one tenth of 0.5.
q: What is the place value of 6 in 3.0462?
a: The 6 stands in the third place after the point, so its place value is 6/1000 = 0.006. Its face value is just 6.

=== 04-simplification
papers: Simplification; Surds & Indices
lead: Order of operations, algebraic identities and sensible approximation, practised on exam-length expressions.
answer: Simplification means reducing a long expression to one value in the right order: brackets, powers or “of”, division and multiplication from left to right, then addition and subtraction from left to right. Harder questions hide an identity such as a² − b² or a cancelling product, so look for a pattern before you calculate.
## Left to right matters more than the letters of BODMAS
In 36 ÷ 6 × 2, division and multiplication rank equally, so work from the left: 6 × 2 = 12. Doing the multiplication first gives 3, which is nearly always offered as an option. The same holds for 20 − 8 + 5, which is 17 and not 7.
Clear nested brackets from the inside: ( ), then { }, then [ ].
## Identities that replace long working
| Given | Asked | Shortcut |
| a + b and ab | a² + b² | (a + b)² − 2ab |
| a + b and ab | a³ + b³ | (a + b)³ − 3ab(a + b) |
| a − b and ab | a³ − b³ | (a − b)³ + 3ab(a − b) |
| x + 1/x = k | x² + 1/x² | k² − 2 |
With a + b = 9 and ab = 14, a² + b² = 81 − 28 = 53 and a³ + b³ = 729 − 378 = 351. You never need to find a and b.
For surds, pairs such as √7 + √6 and √7 − √6 multiply to exactly 1. So if x = √7 + √6, then 1/x = √7 − √6 and x + 1/x = 2√7.
## Products and sums that collapse
(1 − 1/3²)(1 − 1/4²)…(1 − 1/10²) looks long. Split each bracket as (k − 1)(k + 1)/k² and almost everything cancels, leaving (2/10) × (11/3) = 11/15.
## Word problems in this chapter
Heads and legs: 40 animals, hens and goats, with 112 legs. If all were hens there would be 80 legs. The extra 32 legs come two per goat, so there are 16 goats and 24 hens.
When a question says “closest to” or “approximately”, round first. (598.7 + 401.4) ÷ 24.8 is about 1000 ÷ 25 = 40, and exact division only wastes a minute.
q: Is multiplication always done before division in BODMAS?
a: No. They have equal rank and are done in the order they appear from left to right. The same is true of addition and subtraction.
q: What does “of” mean in a simplification question?
a: It means multiplication, but it is done before ordinary division and multiplication. So 24 ÷ 1/2 of 8 is 24 ÷ 4 = 6.
q: How can I get faster at simplification?
a: Learn squares to 30, cubes to 15 and the common fraction and percentage pairs, then look for a common factor or identity before doing any long multiplication.

=== 05-average
papers: Average
lead: Work with totals instead of averages, and most of these questions become one line of subtraction.
answer: Average is the total divided by the number of items. Nearly every exam question becomes easy when you turn each average back into a total: number of items × average. Compare the totals before and after a change, and the missing marks, weight, runs or age is the difference between them.
## Think in totals
Eleven numbers average 40, so the total is 440. The first six average 38 (total 228) and the last six average 43 (total 258). Together that is 486, which counts the sixth number twice. So the sixth number is 486 − 440 = 46. This overlap question is one of the commonest in the sets.
## Use a guess when the numbers are close
For 46, 52, 49, 57 and 51, take 50 as the guess. The differences are −4, +2, −1, +7 and +1, a sum of 5. Shared among five numbers that is 1, so the average is 51.
## What each change does
| Change | Fast way to the answer |
| One person replaced | New value = old value + number of people × rise in average |
| Batter wants a higher average | Runs needed = new average + old innings × rise |
| Every value increased by k | Average also rises by k |
| Every value multiplied by k | Average is multiplied by k |
| Consecutive or evenly spaced numbers | Average = (first + last) ÷ 2 |
A batter averaging 45 after 11 innings wants 48 after the 12th. He needs 48 + 11 × 3 = 81. Check: 495 + 81 = 576, and 576 ÷ 12 = 48.
## Two groups are not averaged by halving
If 20 students average 60 and 30 students average 70, the class average is not 65. The totals are 1200 and 2100, so the answer is 3300 ÷ 50 = 66, pulled towards the bigger group. The same mistake is behind the average speed trap: going at 40 km/h and returning over the same distance at 60 km/h gives 48 km/h, not 50.
Ages need one more step. When a question moves forward by three years, the total age of five people rises by 15, not by 3.
q: How do I find the average of the first n natural numbers?
a: They are evenly spaced, so take (1 + n) ÷ 2. The first 25 natural numbers average 13.
q: What happens to the average when a number equal to the average is added?
a: Nothing. The average stays the same, whether one such number is added or several.
q: When can I average two averages directly?
a: Only when both groups have the same number of items. Otherwise multiply each average by its group size, add, and divide by the total number of items.

=== 06-problems-on-numbers
papers: Linear Equations
lead: Turn an English sentence into an equation. The algebra after that is short.
answer: Problems on numbers describe an unknown number in words: a sum, a difference, a ratio, a fraction or reversed digits. The skill tested is translation. Name the unknown, write one equation for each condition in the order it is stated, solve, and then check the answer in the original sentence.
## From words to symbols
| Phrase | Write |
| 12 less than five times a number | 5x − 12 |
| Exceeds twice the smaller by 7 | L = 2S + 7 |
| A number exceeds 28 by as much as it falls short of 60 | x − 28 = 60 − x |
| Two-digit number with digits a and b | 10a + b |
| Three consecutive odd numbers | x − 2, x, x + 2 |
“Less than” reverses the order: 12 less than 5x is 5x − 12, not 12 − 5x. This is where most wrong equations start.
## Digits that change places
Reversing a two-digit number changes it by 9 times the difference of its digits. If the digits add to 11 and the reversed number is greater by 27, the digits differ by 3. They are 4 and 7, and the number is 47. For three digits, reversing changes the number by 99 times the difference of the first and last digits.
## Sum and product given
When a + b = 15 and ab = 54, do not guess. Use a² + b² = 225 − 108 = 117 and (a − b)² = 225 − 216 = 9, so the difference is 3 and the numbers are 9 and 6.
## Transfer and wrong-operation questions
Two numbers add to 150, and moving 12 from the larger to the smaller makes them equal. Each becomes 75, so they were 87 and 63. The original difference is twice the amount moved, which is the step candidates forget.
A student multiplies by 5/6 instead of 6/5 and gets an answer 22 too small. The gap is 6/5 − 5/6 = 11/30 of the number, so the number is 22 × 30 ÷ 11 = 60.
In fraction questions, keep the numerator and denominator as separate letters if both change. If the question gives a relation between them, use one letter for both.
q: Is it quicker to test the options than to solve the equation?
a: Often, yes. When the options are whole numbers and the condition is short, put the middle option in first. For two unknowns the equation is usually faster.
q: How do I write a three-digit number in algebra?
a: As 100a + 10b + c, where a, b and c are the digits. Writing abc means a × b × c and gives a wrong equation.
q: Why must I check the answer in the question?
a: Because a correct root may not fit the words. An equation can give a negative number or a digit above 9, and the question may have asked for the larger number or the sum instead.

=== 07-problems-on-ages
papers: Ages
lead: Past, present and future ages in one small table, with the difference that never changes.
answer: Age problems connect the ages of two or more people at different times. Take present ages as the unknowns, subtract for “years ago”, add for “years hence”, and form the ratio or sum given. The one fact that saves time is that the difference between two people's ages stays the same for life.
## Set up the table before the equation
A mother and daughter have ages in the ratio 4 : 1. After 12 years the ratio will be 5 : 2. Find their ages.
| Person | Now | After 12 years |
| Mother | 4x | 4x + 12 |
| Daughter | x | x + 12 |
So 2(4x + 12) = 5(x + 12), which gives 3x = 36 and x = 12. The mother is 48 and the daughter 12. After 12 years they are 60 and 24, and 60 : 24 is 5 : 2.
## Let the constant difference do the work
In the same question the difference is 3 parts now and 3 parts later. Because the actual gap cannot change, one part is worth the same both times. The daughter goes from 1 part to 2 parts in 12 years, so one part is 12 years. When the two ratios have equal differences, this answers the question without algebra. If the differences are unequal, scale the ratios first.
## Phrases that change the meaning
- **“5 years ago he was twice as old as she is now”** mixes two times. Subtract from his age only.
- **“20% younger”** and **“20% older”** are not opposites. If Aman is 20% younger than Deep, then Deep is 25% older than Aman.
- **“Sum of the ages of three children after 4 years”** adds 12, because each child grows by 4.
- **“At the time of her birth”** gives the difference directly. A father who was 27 at his daughter's birth is always 27 years older.
## When squares or products appear
If the difference is 6 and the product of the ages is 280, look for factors of 280 that differ by 6: 20 and 14. Factor pairs are faster than the quadratic formula. A question on ages may have a fractional answer such as 3.5 years, so do not reject an option only because it is not whole.
q: What should I take as x in an age problem?
a: Usually the youngest present age, or one part of the ratio. If the ratio is given for a past year, take the past ages as the parts and add the years afterwards.
q: Can the ratio of two ages stay the same over time?
a: Only if both people are the same age. Otherwise the ratio moves closer to 1 : 1 as they grow older, though the difference stays fixed.
q: How do I check an age answer quickly?
a: Put both ages back into the past or future condition. Also check that a parent's age at a child's birth is sensible; it catches many slips.
