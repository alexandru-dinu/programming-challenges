using Primes

for n in 1:9
    res = (
        primes(10^(n-1), 10^n - 1)
        |> filter(p -> (digits(p) |> sort) == 1:n)
        |> xs -> (isempty(xs) ? nothing : maximum(xs))
    )
    println(n, " :: ", res)
end
