#Binomial Distribution
from scipy.stats import binom

n=10
p=0.5
k=6

prob = binom.pmf(k, n, p)
cumulative_prob = binom.cdf(k, n, p)

print("P(X=6),", prob)
print("P(X<=6):", cumulative_prob)

#Exponential Distribution

from scipy.stats import expon
lam = 0.2
x = 5

pdf = expon.pdf(x, scale=1/lam)
cdf = expon.cdf(x, scale=1/lam)

print("f(x=5)", pdf)
print("P(X<=5):", cdf)

#Normal Distribution
from scipy.stats import norm
mu = 50
sigma = 10
x = 60

pdf = norm.pdf(x, mu, sigma)
cdf = norm.cdf(x, mu, sigma)

prob_between = norm.cdf(55, mu, sigma) - norm.cdf(45, mu, sigma)

print("f(x=60):", pdf)
print("P(X<=60):", cdf)
print("P(45<=X<=55):", prob_between)
