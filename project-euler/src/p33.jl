#!/usr/bin/env julia

# Fractions of the form
# (10a+x) / (10x+b) = a/b < 1

res = 1

for a in 1:9
    for b in (a+1):9
        x = 9 * a * b / (10 * a - b)
        if isinteger(x) && x < 10
            global res *= a/b
        end
    end
end

println(res)
