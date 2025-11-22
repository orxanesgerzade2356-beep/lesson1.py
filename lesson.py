questions = [
    ("Azərbaycanin ilk neft mədəniyyəti harada yaranib?",
     ["A) Bibiheybət", "B) Neft Daşları", "C) Balaxanı", "D) Suraxanı"], "C"),

    ("Azərbaycanin ədəbiyyatinda 'Xəmsə' əsərinin müəllifi kimdir?",
     ["A) Füzuli", "B) Nizami Gəncəvi", "C) Məhəmməd Füzuli", "D) Səməd Vurğun"], "B"),

    ("Azərbaycan tarixində 'Şirvanşahlar' dövləti hansı dövrdə mövcud olub?",
     ["A) 9-16 əsrlər", "B) 10-15 əsrlər", "C) 12-18 əsrlər", "D) 8-12 əsrlər"], "A"),

    ("Azərbaycanin ən yüksək dağı hansidir?",
     ["A) Bazardüzü", "B) Şahdağ", "C) Tufandağ", "D) Kapaz"], "A"),

    ("Xəzər dənizinin ən dərin nöqtəsi təxminən neçə metrdir?",
     ["A) 1025", "B) 1200", "C) 995", "D) 1100"], "A"),

    ("Azərbaycanin Milli Musiqi Günü nə vaxt qeyd olunur?",
     ["A) 18 sentyabr", "B) 19 sentyabr", "C) 20 sentyabr", "D) 21 sentyabr"], "B"),

    ("Azərbaycanın Nobel mükafatı almış ilk alimi kimdir?",
     ["A) Lütfi Zadə", "B) Lev Landau", "C) Nəsirəddin Tusi", "D) Nobel mükafatı alan azərbaycanlı yoxdur"], "D")
]

prizes=[100, 200, 500, 1000, 2000, 5000, 10000]

money=0

for i in range(len(questions)):
    q, opts, correct = questions[i]
    print("\nQuestion", i+1, "-", prizes[i], "AZN")
    print(q)
    for o in opts:
        print(o)

    while True:
        try:
            ans=input("Your answer (A/B/C/D): ").lower()
            if ans not in ["a","b","c","d"]:
                raise ValueError()
            break
        except:
            print("Error")

    if ans==correct.lower():
        money = prizes[i]
        print("Correct! Current amount:", money)
    else:
        print("Wrong! Correct answer:", correct)
        print("You leave with:", money)
        break

print("\nGame over. Total won:", money)