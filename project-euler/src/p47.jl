using Primes

n = 100
window = [length(factor(n + i)) for i in 0:3]
while !all(==(4), window)
    popfirst!(window)
    push!(window, length(factor(n + 4)))
    global n += 1
end

println(n)
