# -*- coding: utf-8 -*-
"""Economics (high school course), 8 units."""
from us_ss_common import TERM, unit
from tx_own import nq, it


def UNITS():
    return [u() for u in (basics, systems, supply_demand, markets, business, money, macro, personal)]


def money_(x):
    return "${:,.2f}".format(x) if x != int(x) else "${:,}".format(int(x))


def E(dom, code, slug, title, short, std, what, kb, ks, think, ex, mist, faq, T, TFt, TFf, topic, calc=None):
    from us_ss import H
    return H(dom, code, slug, title, short, std, what, kb, ks, think, ex, mist, faq, T, TFt, TFf, topic, "economics", calc=calc)


def basics():
    def calc(R):
        k = R.choice(["oc", "oc2", "ppc"])
        if k == "oc":
            a, b = R.sample([("study for a test", "watch a movie"), ("work a shift for $60", "go to a concert"), ("buy a bike", "buy a phone"),
                             ("plant corn", "plant wheat"), ("build a park", "build a parking lot"), ("save $200", "take a trip")], 1)[0]
            return it("Jordan can either %s or %s and chooses to %s. What is the opportunity cost?" % (a, b, a), "the chance to %s" % b,
                      ["the chance to %s" % a, "nothing, because Jordan chose freely", "the price of both choices together"],
                      "The opportunity cost is the next-best choice given up: the chance to %s." % b)
        if k == "oc2":
            w = R.choice([12, 15, 18, 20, 25])
            h = R.choice([2, 3, 4, 5])
            t = R.choice([10, 15, 20, 30])
            return nq("Maya earns $%d an hour. She skips %d hours of work to go to a game, and the ticket costs $%d. What is the total cost of going?" % (w, h, t),
                      w * h + t, [t, w * h, w + t, w * h - t], "dollars",
                      "Total cost = ticket + wages given up = $%d + $%d × %d = $%d." % (t, w, h, w * h + t))
        a = R.choice([100, 120, 150, 200, 240])
        b = R.choice([2, 3, 4, 5])
        return it("A farm can grow %d tons of wheat or %d tons of corn, or any straight-line mix of the two. What is the opportunity cost of 1 ton of corn?" % (a, a // b),
                  "%d tons of wheat" % b, ["%d tons of wheat" % (b + 1), "1 ton of wheat", "%d tons of corn" % b],
                  "Giving up all %d tons of wheat gives %d tons of corn, so 1 ton of corn costs %d ÷ %d = %d tons of wheat." % (a, a // b, a, a // b, b))
    return E("E", "D2.Eco.1.9-12", "scarcity-and-economic-choices", "Scarcity, Choices and Opportunity Cost", "Scarcity and Choices",
             "Scarcity, the factors of production, trade-offs and opportunity cost, the production possibilities curve and thinking at the margin.",
             "scarcity, factors of production, opportunity cost, trade-offs, incentives and the production possibilities curve",
             "Every choice has a cost", "Resources are limited but wants are not, so every choice gives something up. The value of the next-best option is the opportunity cost.",
             "<p>Economics studies how people use limited resources to meet unlimited wants. Because of scarcity, every society must decide what to produce, how to produce it and for whom. The four factors of production are land (natural resources), labor, capital (tools and buildings) and entrepreneurship.</p>"
             "<p>Every choice involves a trade-off. The opportunity cost is the value of the next-best alternative given up. A production possibilities curve shows the most an economy can make of two goods; points on the curve are efficient, points inside are inefficient and points outside cannot be reached now.</p>",
             [("You spend Saturday working instead of hiking or reading. You would rather hike than read. What is the opportunity cost?", ["List the options you gave up: hiking and reading.", "The opportunity cost is only the next-best one: hiking."], "The hike"),
              ("Is a delivery truck land, labor, capital or entrepreneurship?", ["It is a tool made by people to produce goods and services.", "Human-made tools and equipment are capital."], "Capital")],
             ["Adding up every option you gave up. The opportunity cost is only the next-best one.",
              "Calling money capital. In economics, capital means tools, machines and buildings used to produce goods.",
              "Thinking scarcity means a shortage. Scarcity always exists because wants are unlimited."],
             [("What is the difference between scarcity and a shortage?", "Scarcity is permanent: resources are limited compared with wants. A shortage is temporary: buyers want more of a good than is available at the current price."),
              ("What are the four factors of production?", "Land (natural resources), labor (human effort), capital (tools, machines and buildings) and entrepreneurship (organizing the others and taking risks)."),
              ("What does thinking at the margin mean?", "Deciding about one more unit of something by comparing its extra benefit with its extra cost.")],
             [TERM("Key terms", [
                 ("scarcity", "unlimited wants but limited resources"), ("opportunity cost", "the value of the next-best choice given up"),
                 ("trade-off", "giving up one thing to get another"), ("land", "natural resources used in production"),
                 ("labor", "human effort used in production"), ("capital", "tools and buildings used to make goods"),
                 ("entrepreneurship", "taking risks to start a business"), ("goods", "physical items that satisfy wants"),
                 ("services", "actions that satisfy wants"), ("incentive", "something that motivates a choice"),
                 ("marginal benefit", "the extra gain from one more unit"), ("productivity", "output per worker or per hour"),
                 ("efficiency", "using resources without waste")]),
              ("Which factor of production?", [
                  ("a farmer's field", "land"), ("oil under the ground", "land"), ("a river used for fishing", "land"), ("timber in a forest", "land"),
                  ("a nurse caring for patients", "labor"), ("a teacher's work in class", "labor"), ("a programmer writing code", "labor"), ("a driver delivering packages", "labor"),
                  ("a tractor", "capital"), ("a factory building", "capital"), ("a delivery truck", "capital"), ("a computer used at work", "capital"),
                  ("starting a new bakery", "entrepreneurship"), ("risking savings on a new app", "entrepreneurship")],
               "Which factor of production is this: {k}?", None),
              ("Production possibilities", [
                  ("a point on the curve", "all resources are used efficiently"), ("a point inside the curve", "some resources are unused"),
                  ("a point outside the curve", "cannot be reached with current resources"), ("the curve shifts outward", "the economy can produce more"),
                  ("the curve shifts inward", "the economy can produce less"), ("a bowed-out curve", "opportunity costs increase"),
                  ("new technology", "shifts the curve outward"), ("a natural disaster", "shifts the curve inward"),
                  ("more workers", "shifts the curve outward"), ("high unemployment", "moves the economy inside the curve")],
               "On a production possibilities curve, what does this show: {k}?", "What on a production possibilities curve shows this: {v}?")],
             ["Scarcity exists because wants are unlimited and resources are limited.",
              "Opportunity cost is the value of the next-best alternative.",
              "Capital includes tools, machines and buildings.",
              "Land includes all natural resources.",
              "A point inside the production possibilities curve is inefficient.",
              "New technology can shift the production possibilities curve outward.",
              "An incentive is something that motivates people to act.",
              "Every choice involves a trade-off.",
              "Entrepreneurs take risks to combine resources in new ways."],
             [("Opportunity cost is the total of every option given up.", "It is only the value of the next-best option."),
              ("In economics, capital means money in a bank.", "Capital means tools, machines and buildings."),
              ("Scarcity only affects poor countries.", "Every society faces scarcity."),
              ("A point outside the curve is the most efficient point.", "A point outside cannot be reached with current resources."),
              ("Labor means natural resources such as water and minerals.", "Natural resources are land; labor is human effort."),
              ("Services are physical items you can touch.", "Services are actions; goods are physical items."),
              ("Higher unemployment shifts the curve outward.", "Unemployment moves the economy inside the curve."),
              ("A shortage and scarcity mean the same thing.", "Scarcity is permanent; a shortage is temporary at a given price.")],
             "scarcity and choices", calc)


def systems():
    return E("E", "D2.Eco.3.9-12", "economic-systems", "Economic Systems", "Economic Systems",
             "How traditional, command, market and mixed economies answer the basic economic questions, and the features of the U.S. free enterprise system.",
             "traditional, command, market and mixed economies, free enterprise, private property, profit and the role of government",
             "Who decides what to produce?", "Every economy answers what, how and for whom to produce. Market economies let buyers and sellers decide; command economies let the government decide.",
             "<p>Traditional economies follow custom; command economies are run by central government planners; market economies rely on private owners, prices and competition. Almost every modern country has a mixed economy that combines markets with some government role.</p>"
             "<p>The United States has a free enterprise (capitalist) system: private property, voluntary exchange, the profit motive and competition. Government still protects property and contracts, provides public goods such as roads and national defense, regulates some markets and offers a safety net.</p>",
             [("In which system does the government decide how many cars to make?", ["Central planners set production goals.", "That is a command economy."], "A command economy"),
              ("Why does the U.S. count as a mixed economy?", ["Most decisions are made by private buyers and sellers.", "The government also regulates, taxes and provides public goods."], "Markets plus a government role")],
             ["Thinking the U.S. is a pure market economy. Government plays a real role, so it is mixed.",
              "Mixing up a command economy (government plans) with a traditional economy (custom decides).",
              "Thinking profit is only greed. The profit motive gives people an incentive to produce what buyers want."],
             [("What are the three basic economic questions?", "What goods and services should be produced, how should they be produced, and for whom should they be produced."),
              ("What is free enterprise?", "An economic system in which private businesses compete for profit with little government control, also called capitalism."),
              ("What is a public good?", "A good or service, such as national defense or streetlights, that everyone can use and that one person's use does not reduce for others.")],
             [TERM("Economic systems", [
                 ("traditional economy", "custom and habit decide what is made"), ("command economy", "central planners decide what is made"),
                 ("market economy", "buyers and sellers decide through prices"), ("mixed economy", "markets combined with a government role"),
                 ("free enterprise", "private businesses compete for profit"), ("socialism", "government owns major industries"),
                 ("communism", "government owns nearly all property"), ("capitalism", "private ownership of resources and businesses"),
                 ("laissez-faire", "the government stays out of the economy"), ("central planning", "the state sets production goals"),
                 ("privatization", "selling state-owned firms to private owners"), ("nationalization", "the government takes over private firms")]),
              TERM("Features of free enterprise", [
                  ("private property", "people may own and use resources"), ("profit motive", "the desire to earn more than costs"),
                  ("competition", "rivalry among sellers for buyers"), ("voluntary exchange", "people trade only when both agree"),
                  ("consumer sovereignty", "buyers decide what sells"), ("public good", "a good everyone can use, like national defense"),
                  ("safety net", "programs that help people in hard times"), ("regulation", "rules government sets for businesses"),
                  ("externality", "a side effect on people outside a trade"), ("contract", "a legally binding agreement"),
                  ("invisible hand", "self-interest guiding markets to serve society"), ("standard of living", "the level of material well-being")]),
              ("Which system?", [
                  ("A village farms the way its ancestors did.", "a traditional economy"), ("Herders follow the same seasonal routes as their parents.", "a traditional economy"),
                  ("Jobs pass from parents to children by custom.", "a traditional economy"), ("A ministry sets the number of shoes each factory makes.", "a command economy"),
                  ("The state sets all prices and wages.", "a command economy"), ("Planners decide which crops every farm grows.", "a command economy"),
                  ("Prices rise and fall with supply and demand alone.", "a market economy"), ("Anyone may open a shop without permission.", "a market economy"),
                  ("Private firms decide what to make with no rules at all.", "a market economy"), ("Private firms compete, but the state runs schools and roads.", "a mixed economy"),
                  ("Businesses set prices, and the state sets a minimum wage.", "a mixed economy"), ("Most firms are private, with public health insurance.", "a mixed economy")],
               "{k} Which economic system does this describe?", None)],
             ["Every economy must decide what, how and for whom to produce.",
              "In a command economy the government makes most economic decisions.",
              "In a market economy prices guide what is produced.",
              "The United States has a mixed economy.",
              "Private property is a key feature of free enterprise.",
              "The profit motive encourages businesses to produce what people want.",
              "National defense is an example of a public good.",
              "Adam Smith described the invisible hand of the market.",
              "Pollution is an example of a negative externality."],
             [("The United States has a pure command economy.", "The U.S. has a mixed economy based mostly on markets."),
              ("In a traditional economy, prices decide what is produced.", "Custom decides in a traditional economy; prices decide in a market economy."),
              ("Competition usually raises prices and lowers quality.", "Competition usually lowers prices and improves quality."),
              ("Voluntary exchange means one side is forced to trade.", "Voluntary exchange means both sides agree to trade."),
              ("In a market economy, government planners set all prices.", "In a market economy prices are set by supply and demand."),
              ("A public good can be used by only one person at a time.", "A public good can be used by many people at once."),
              ("Privatization means the government takes over private firms.", "That is nationalization; privatization sells state firms to private owners."),
              ("Laissez-faire means strict government control of business.", "Laissez-faire means the government stays out of the economy.")],
             "economic systems")


def supply_demand():
    def calc(R):
        k = R.choice(["eq", "short", "surplus", "elastic"])
        if k == "eq":
            p = R.choice([2, 3, 4, 5, 6, 8])
            rows = [(p - 2, 80, 20), (p - 1, 70, 35), (p, 55, 55), (p + 1, 40, 70), (p + 2, 30, 85)]
            tbl = "<table class='sn-table'><tr><th>Price</th><th>Quantity demanded</th><th>Quantity supplied</th></tr>%s</table>" % "".join(
                "<tr><td>$%d</td><td>%d</td><td>%d</td></tr>" % r for r in rows)
            return it("Look at the table. What is the equilibrium price?%s" % tbl, "$%d" % p, ["$%d" % (p - 1), "$%d" % (p + 1), "$%d" % (p + 2)],
                      "At $%d the quantity demanded equals the quantity supplied (55), so $%d is the equilibrium price." % (p, p))
        if k in ("short", "surplus"):
            d, s = R.choice([(90, 40), (75, 30), (120, 70), (60, 25), (100, 55)])
            if k == "surplus":
                d, s = s, d
                return nq("At a price of $%d, buyers want %d units and sellers offer %d units. How large is the surplus?" % (R.choice([9, 12, 15]), d, s),
                          s - d, [s, d, s + d], "units", "Surplus = quantity supplied − quantity demanded = %d − %d = %d units." % (s, d, s - d))
            return nq("At a price of $%d, buyers want %d units and sellers offer %d units. How large is the shortage?" % (R.choice([2, 3, 4]), d, s),
                      d - s, [d, s, d + s], "units", "Shortage = quantity demanded − quantity supplied = %d − %d = %d units." % (d, s, d - s))
        p1, p2 = R.choice([(10, 12), (20, 22), (5, 6), (40, 44), (50, 60)])
        q1 = R.choice([100, 200, 400, 500])
        pct_p = (p2 - p1) / p1 * 100
        f = R.choice([0.5, 2, 3])
        pct_q = pct_p * f
        q2 = q1 * (1 - pct_q / 100)
        ans = "elastic" if f > 1 else "inelastic"
        return it("When the price rises from $%d to $%d, the quantity demanded falls from %d to %s. Is demand elastic or inelastic?" % (p1, p2, q1, "{:,}".format(int(round(q2)))),
                  ans, ["inelastic" if ans == "elastic" else "elastic", "unit elastic", "perfectly inelastic"],
                  "Price rose %d%% and quantity fell %d%%. Quantity changed %s than price, so demand is %s." % (pct_p, pct_q, "more" if f > 1 else "less", ans))
    return E("E", "D2.Eco.4.9-12", "supply-and-demand", "Supply, Demand and Prices", "Supply and Demand",
             "The laws of demand and supply, shifts of the curves, equilibrium, shortages and surpluses, price controls and elasticity.",
             "the laws of demand and supply, shifts in demand and supply, equilibrium price, shortages, surpluses, price ceilings and floors, elasticity",
             "Prices balance buyers and sellers", "Buyers want more at lower prices and sellers offer more at higher prices. The equilibrium price is where the amounts match.",
             "<p>The law of demand says that as price rises, the quantity demanded falls. The law of supply says that as price rises, the quantity supplied rises. A change in price moves along a curve; a change in another factor (income, tastes, costs, technology, number of buyers or sellers) shifts the whole curve.</p>"
             "<p>The equilibrium price is where quantity demanded equals quantity supplied. Below it there is a shortage; above it there is a surplus. A price ceiling (such as rent control) set below equilibrium causes shortages; a price floor (such as a minimum wage) set above it causes surpluses. Demand is elastic when quantity changes by a larger percent than price.</p>",
             [("A new study says carrots improve eyesight. What happens to the demand for carrots?", ["Tastes change in favor of carrots.", "The whole demand curve shifts to the right."], "Demand increases (shifts right)"),
              ("A frost destroys half the orange crop. What happens to the price of oranges?", ["Supply falls, so the supply curve shifts left.", "With the same demand, the equilibrium price rises."], "The price rises")],
             ["Confusing a change in quantity demanded (a move along the curve, caused by price) with a change in demand (a shift of the whole curve).",
              "Thinking a price ceiling is set above the market price. To have an effect it is set below, which causes shortages.",
              "Thinking higher demand lowers prices. More demand with the same supply raises the price."],
             [("What causes the demand curve to shift?", "Changes in income, consumer tastes, the prices of related goods (substitutes and complements), expectations and the number of buyers."),
              ("What causes the supply curve to shift?", "Changes in the cost of inputs, technology, taxes and subsidies, expectations and the number of sellers."),
              ("What is elasticity of demand?", "How much the quantity demanded responds to a change in price; demand for necessities with few substitutes tends to be inelastic.")],
             [("What happens to demand or supply?", [
                 ("Consumers' incomes rise and the good is normal.", "demand increases"), ("A popular celebrity starts using the product.", "demand increases"),
                 ("The price of a substitute good rises.", "demand increases"), ("The price of a complementary good rises.", "demand decreases"),
                 ("A health warning is issued about the product.", "demand decreases"), ("Buyers expect the price to fall next month.", "demand decreases"),
                 ("The cost of raw materials rises.", "supply decreases"), ("New technology lowers production costs.", "supply increases"),
                 ("Many new firms enter the market.", "supply increases"), ("The government taxes each unit sold.", "supply decreases"),
                 ("The government gives producers a subsidy.", "supply increases"), ("A storm destroys many factories.", "supply decreases")],
               "{k} What happens in the market for this good?", None),
              TERM("Key terms", [
                  ("law of demand", "higher price means lower quantity demanded"), ("law of supply", "higher price means higher quantity supplied"),
                  ("equilibrium price", "where quantity demanded equals quantity supplied"), ("shortage", "quantity demanded is greater than quantity supplied"),
                  ("surplus", "quantity supplied is greater than quantity demanded"), ("price ceiling", "a legal maximum price"),
                  ("price floor", "a legal minimum price"), ("substitute", "a good used in place of another"),
                  ("complement", "a good used together with another"), ("elastic demand", "quantity responds strongly to price"),
                  ("inelastic demand", "quantity responds weakly to price"), ("subsidy", "a government payment to producers"),
                  ("rationing", "dividing up scarce goods by a rule other than price")]),
              ("Substitutes or complements?", [
                  ("butter and margarine", "substitutes"), ("tea and coffee", "substitutes"), ("buses and trains", "substitutes"), ("pens and pencils", "substitutes"),
                  ("movie tickets and streaming services", "substitutes"), ("hot dogs and hot dog buns", "complements"), ("printers and ink", "complements"),
                  ("cars and gasoline", "complements"), ("phones and phone chargers", "complements"), ("peanut butter and jelly", "complements"),
                  ("skis and ski lift tickets", "complements"), ("beef and chicken", "substitutes")],
               "Are {k} substitutes or complements?", None, ("normal goods", "public goods"))],
             ["As price rises, the quantity demanded falls.",
              "As price rises, the quantity supplied rises.",
              "A shortage happens when the price is below equilibrium.",
              "A price ceiling set below equilibrium causes shortages.",
              "A minimum wage is an example of a price floor.",
              "New technology usually increases supply.",
              "A rise in the price of a substitute increases demand for a good.",
              "Demand for insulin is very inelastic.",
              "A surplus usually pushes prices down."],
             [("A higher price increases the quantity demanded.", "A higher price decreases the quantity demanded."),
              ("A change in price shifts the whole demand curve.", "A change in price moves along the curve; other factors shift it."),
              ("A price ceiling set below equilibrium causes a surplus.", "It causes a shortage."),
              ("Rent control is an example of a price floor.", "Rent control is a price ceiling; a minimum wage is a price floor."),
              ("Higher costs for raw materials increase supply.", "Higher input costs decrease supply."),
              ("Cars and gasoline are substitutes.", "Cars and gasoline are complements."),
              ("A surplus usually pushes prices up.", "A surplus usually pushes prices down."),
              ("Demand is elastic when quantity barely changes with price.", "That is inelastic demand.")],
             "supply and demand", calc)


def markets():
    return E("E", "D2.Eco.4.9-12", "market-structures", "Market Structures and Competition", "Market Structures",
             "Perfect competition, monopolistic competition, oligopoly and monopoly, barriers to entry, and how government promotes competition.",
             "perfect competition, monopolistic competition, oligopoly, monopoly, barriers to entry, antitrust laws and regulation",
             "From many sellers to one", "Markets range from perfect competition with many sellers to monopoly with one. Fewer sellers usually means more control over price.",
             "<p>In perfect competition, many firms sell identical products and no one controls the price, as in many farm markets. In monopolistic competition, many firms sell similar but differentiated products, such as restaurants. An oligopoly has a few large firms, such as airlines. A monopoly has a single seller with no close substitutes.</p>"
             "<p>Barriers to entry such as high start-up costs, patents and control of resources keep new firms out. Natural monopolies, such as local water systems, are often regulated. Antitrust laws such as the Sherman Act (1890) and the Clayton Act (1914) ban practices that block competition, such as price fixing.</p>",
             [("Which market structure fits the fast-food restaurants in a city?", ["There are many sellers.", "Their products are similar but not identical (different menus and brands)."], "Monopolistic competition"),
              ("Why is a city's water company often a natural monopoly?", ["Building a second set of pipes would waste money.", "One firm can serve everyone at the lowest cost."], "One firm serves the market most cheaply")],
             ["Mixing up monopolistic competition (many sellers of differentiated products) with monopoly (one seller).",
              "Thinking an oligopoly has only two firms. It has a few large firms that dominate the market.",
              "Thinking all monopolies are illegal. Some, such as patents and regulated utilities, are allowed."],
             [("What is a barrier to entry?", "Anything that makes it hard for new firms to enter a market, such as high start-up costs, patents, licenses or control of a key resource."),
              ("What is price fixing?", "An illegal agreement among competing firms to set prices instead of competing."),
              ("What is product differentiation?", "Making a product seem different from rivals through brand, quality, design or service, so buyers will choose it.")],
             [TERM("Market structures and terms", [
                 ("perfect competition", "many sellers of identical products"), ("monopolistic competition", "many sellers of slightly different products"),
                 ("oligopoly", "a few large firms dominate a market"), ("monopoly", "a single seller with no close substitutes"),
                 ("natural monopoly", "one firm serves the market most cheaply"), ("barrier to entry", "something that keeps new firms out"),
                 ("price fixing", "rivals agreeing on prices"), ("cartel", "a group of producers that limits output"),
                 ("antitrust law", "a law that promotes competition"), ("merger", "two companies join to form one"),
                 ("product differentiation", "making a product stand out from rivals"), ("patent", "the exclusive right to sell an invention"),
                 ("price taker", "a firm that must accept the market price")]),
              ("Which market structure?", [
                  ("wheat farmers selling at the market price", "perfect competition"), ("many sellers of the same kind of corn", "perfect competition"),
                  ("a city's many hair salons", "monopolistic competition"), ("brands of shampoo on a store shelf", "monopolistic competition"),
                  ("the many pizza places in a town", "monopolistic competition"), ("a few airlines serving most flights", "oligopoly"),
                  ("a few companies making most cars", "oligopoly"), ("three main mobile phone networks", "oligopoly"),
                  ("the only water company in a city", "monopoly"), ("a drug company with a patent on a new medicine", "monopoly"),
                  ("the only power company in a region", "monopoly"), ("a few firms making most breakfast cereal", "oligopoly")],
               "Which market structure best fits this: {k}?", None),
              ("Laws and agencies", [
                  ("Sherman Antitrust Act", "banned trusts that restrain trade"), ("Clayton Antitrust Act", "banned unfair practices such as some mergers"),
                  ("Federal Trade Commission", "protects consumers and enforces competition"), ("Interstate Commerce Act", "first regulated railroad rates"),
                  ("Food and Drug Administration", "checks the safety of food and medicine"), ("Consumer Product Safety Commission", "sets safety rules for products"),
                  ("Environmental Protection Agency", "enforces rules on pollution"), ("Federal Communications Commission", "regulates radio, TV and phone services"),
                  ("Securities and Exchange Commission", "regulates the stock market"), ("Occupational Safety and Health Administration", "sets workplace safety rules")],
               "What does the {k} do?", "Which law or agency {v}?")],
             ["Perfect competition has many sellers of identical products.",
              "A monopoly is a market with a single seller.",
              "An oligopoly is dominated by a few large firms.",
              "Restaurants are an example of monopolistic competition.",
              "Patents create a legal barrier to entry.",
              "Price fixing among competitors is illegal in the United States.",
              "The Sherman Antitrust Act was passed in 1890.",
              "A natural monopoly is often regulated by government.",
              "Firms in perfect competition are price takers."],
             [("An oligopoly has only one seller.", "A monopoly has one seller; an oligopoly has a few."),
              ("Firms in perfect competition set their own high prices.", "They must accept the market price."),
              ("Monopolistic competition has one seller of a unique product.", "It has many sellers of differentiated products."),
              ("All monopolies are illegal in the United States.", "Some, such as patents and regulated utilities, are legal."),
              ("A cartel works to increase output and lower prices.", "A cartel limits output to raise prices."),
              ("The FDA regulates the stock market.", "The SEC regulates the stock market; the FDA checks food and drugs."),
              ("Barriers to entry make it easy for new firms to start.", "Barriers to entry keep new firms out."),
              ("Wheat farming is an example of a monopoly.", "Wheat farming is close to perfect competition.")],
             "market structures")


def business():
    def calc(R):
        k = R.choice(["profit", "rev", "prod"])
        if k == "profit":
            p, q, c = R.choice([4, 5, 6, 8, 12]), R.choice([200, 300, 500, 800]), R.choice([400, 600, 900, 1200])
            return nq("A company sells %d units at $%d each. Its total costs are $%s. What is its profit?" % (q, p, "{:,}".format(c)), p * q - c,
                      [p * q, p * q + c, c - p * q if c > p * q else c], "dollars",
                      "Profit = revenue − costs = %d × $%d − $%s = $%s." % (q, p, "{:,}".format(c), "{:,}".format(p * q - c))) if p * q > c else None
        if k == "rev":
            p, q = R.choice([3, 7, 9, 15, 25]), R.choice([40, 120, 250, 600])
            return nq("A store sells %d items at $%d each. What is its total revenue?" % (q, p), p * q, [p + q, p * q / 2, p * q + p], "dollars",
                      "Total revenue = price × quantity = $%d × %d = $%s." % (p, q, "{:,}".format(p * q)))
        w = R.choice([2, 3, 4, 5])
        o = R.choice([10, 12, 15, 20])
        return nq("A bakery makes %d loaves an hour with %d workers. A new oven lets the same workers make %d loaves an hour. By how many loaves an hour did output rise?" % (o * w, w, o * w + w * 3),
                  w * 3, [o * w + w * 3, 3, w], "loaves", "Increase = %d − %d = %d loaves an hour." % (o * w + w * 3, o * w, w * 3))
    return E("E", "D2.Eco.2.9-12", "business-and-labor", "Business Organizations and Labor", "Business and Labor",
             "Sole proprietorships, partnerships and corporations, profit and costs, the labor market, wages, unions and collective bargaining.",
             "forms of business, revenue, costs and profit, stocks and bonds, the labor market, wages, unions and labor laws",
             "How businesses and workers meet", "Businesses can be owned by one person, partners or shareholders. Wages are set in the labor market by the supply of and demand for workers.",
             "<p>A sole proprietorship is owned by one person, who keeps all profits but has unlimited liability. A partnership has two or more owners. A corporation is owned by shareholders and offers limited liability, so owners can lose only what they invested. Profit is total revenue minus total costs.</p>"
             "<p>Wages depend on the supply of and demand for labor: skills in short supply earn more. Workers may join unions to bargain collectively for pay and conditions. Laws such as the Fair Labor Standards Act (1938) set a minimum wage, overtime pay and limits on child labor.</p>",
             [("Why do many large businesses become corporations?", ["Owners have limited liability.", "Corporations can raise money by selling stock."], "Limited liability and easier fundraising"),
              ("Why do surgeons earn more than cashiers?", ["Few people have the training to be surgeons, so the supply of labor is small.", "Demand for their skills is high."], "Their skills are scarce and in demand")],
             ["Mixing up revenue (money taken in) with profit (revenue minus costs).",
              "Thinking a sole proprietor has limited liability. Their personal property is at risk for business debts.",
              "Mixing up stocks (ownership) with bonds (loans to a company or government)."],
             [("What is limited liability?", "A protection that means owners of a corporation can lose only the money they invested, not their personal property."),
              ("What is collective bargaining?", "Negotiation between a union, representing workers as a group, and an employer over wages, hours and working conditions."),
              ("What is the difference between fixed and variable costs?", "Fixed costs, such as rent, stay the same whatever the output; variable costs, such as materials, change with output.")],
             [TERM("Business terms", [
                 ("sole proprietorship", "a business owned by one person"), ("partnership", "a business owned by two or more people"),
                 ("corporation", "a business owned by shareholders"), ("limited liability", "owners can lose only what they invested"),
                 ("unlimited liability", "owners are personally responsible for debts"), ("stock", "a share of ownership in a company"),
                 ("bond", "a loan to a company or government"), ("dividend", "a share of profits paid to stockholders"),
                 ("revenue", "money a business takes in from sales"), ("profit", "revenue minus costs"),
                 ("fixed cost", "a cost that does not change with output"), ("variable cost", "a cost that rises with output"),
                 ("franchise", "the right to sell a company's products under its name")]),
              TERM("Labor terms", [
                  ("labor union", "workers organized to bargain together"), ("collective bargaining", "a union and employer negotiate a contract"),
                  ("strike", "workers stop working to press demands"), ("minimum wage", "the lowest hourly pay allowed by law"),
                  ("overtime", "extra pay for hours beyond a set number"), ("human capital", "the skills and knowledge of workers"),
                  ("labor force", "people working or looking for work"), ("right-to-work law", "workers cannot be required to join a union"),
                  ("mediation", "a neutral person helps the sides agree"), ("arbitration", "a neutral person makes a binding decision"),
                  ("outsourcing", "hiring outside firms to do work"), ("benefits", "pay in forms other than wages, such as health insurance")]),
              ("Which form of business?", [
                  ("one person owns a food truck and keeps all profits", "sole proprietorship"), ("a single owner is personally liable for all debts", "sole proprietorship"),
                  ("a painter works for herself with no co-owners", "sole proprietorship"), ("two dentists share ownership of a clinic", "partnership"),
                  ("three friends own a shop and share its profits", "partnership"), ("a law firm owned jointly by its senior lawyers", "partnership"),
                  ("a firm sells shares on the stock exchange", "corporation"), ("owners can lose only what they invested", "corporation"),
                  ("a company run by a board elected by shareholders", "corporation"), ("a group of farmers that owns a grain mill together", "cooperative"),
                  ("a store owned by the customers who shop there", "cooperative"), ("a business that pays profits to member-owners by use", "cooperative")],
               "Which form of business is this: {k}?", None, ("nonprofit",))],
             ["A sole proprietorship has only one owner.",
              "Corporations offer their owners limited liability.",
              "Profit equals total revenue minus total costs.",
              "A stock represents part ownership of a company.",
              "A bond is a loan to a company or government.",
              "Labor unions bargain collectively for their members.",
              "The Fair Labor Standards Act set a federal minimum wage.",
              "Rent is usually a fixed cost.",
              "Workers with scarce skills tend to earn higher wages."],
             [("Revenue and profit mean the same thing.", "Profit is revenue minus costs."),
              ("Owners of a corporation have unlimited liability.", "Corporate owners have limited liability."),
              ("A bond gives its holder part ownership of a company.", "A stock gives ownership; a bond is a loan."),
              ("Materials used in production are fixed costs.", "Materials are variable costs that rise with output."),
              ("In arbitration, the two sides reach an agreement alone.", "In arbitration a neutral person makes a binding decision."),
              ("A right-to-work law requires workers to join a union.", "It means workers cannot be required to join a union."),
              ("A sole proprietor's home is safe from business debts.", "A sole proprietor has unlimited liability for business debts."),
              ("Human capital means the machines a business owns.", "Human capital is workers' skills and knowledge.")],
             "business and labor", calc)


def money():
    def calc(R):
        k = R.choice(["simple", "multiplier", "loan"])
        if k == "simple":
            P, r, t = R.choice([500, 1000, 2000, 2500, 4000]), R.choice([2, 3, 4, 5]), R.choice([2, 3, 4, 5])
            i = P * r * t / 100
            return nq("You deposit $%s at %d%% simple interest a year. How much interest do you earn in %d years?" % ("{:,}".format(P), r, t), i,
                      [P * r / 100, P + i, i * 2], "dollars", "Interest = principal × rate × time = $%s × 0.0%d × %d = $%s." % ("{:,}".format(P), r, t, "{:,}".format(int(i))))
        if k == "multiplier":
            rr = R.choice([10, 20, 25, 5])
            dep = R.choice([100, 500, 1000, 2000])
            m = 100 // rr
            return nq("The reserve requirement is %d%%. A new deposit of $%s is made. What is the most that total deposits in the banking system can grow to from it?" % (rr, "{:,}".format(dep)),
                      dep * m, [dep * rr / 100, dep * (100 - rr) / 100, dep + rr], "dollars",
                      "Money multiplier = 1 ÷ %s = %d, so deposits can grow to $%s × %d = $%s." % ("0.%02d" % rr if rr < 100 else "1", m, "{:,}".format(dep), m, "{:,}".format(dep * m)))
        P, r = R.choice([1000, 2000, 5000]), R.choice([4, 6, 8, 10])
        return nq("You borrow $%s for one year at %d%% interest. How much do you repay in total?" % ("{:,}".format(P), r), P * (1 + r / 100),
                  [P * r / 100, P, P * (1 + 2 * r / 100)], "dollars", "Total = $%s + %d%% of $%s = $%s." % ("{:,}".format(P), r, "{:,}".format(P), "{:,}".format(int(P * (1 + r / 100)))))
    return E("E", "D2.Eco.5.9-12", "money-banking-and-the-federal-reserve", "Money, Banking and the Federal Reserve", "Money and Banking",
             "The functions and features of money, how banks create money and earn profit, interest, and how the Federal Reserve uses monetary policy.",
             "functions of money, banks and interest, fractional reserve banking, the Federal Reserve and monetary policy",
             "Money, banks and the Fed", "Money is a medium of exchange, a unit of account and a store of value. The Federal Reserve manages the money supply to keep prices stable.",
             "<p>Money serves as a medium of exchange, a unit of account and a store of value. Good money is durable, portable, divisible, uniform, scarce and accepted. Modern U.S. money is fiat money: it has value because the government declares it legal tender and people trust it.</p>"
             "<p>Banks keep a fraction of deposits as reserves and lend the rest, which creates new money. They earn profit from the difference between the interest they charge and the interest they pay. The Federal Reserve, the central bank, uses monetary policy, such as setting a target for the federal funds rate, to fight inflation or support employment.</p>",
             [("If the Fed wants to slow down inflation, what does it usually do?", ["It raises its target for interest rates.", "Borrowing becomes more costly, so spending slows."], "Raises interest rates"),
              ("Which function of money is used when you compare prices in dollars?", ["A common measure lets you compare values.", "That is a unit of account."], "Unit of account")],
             ["Mixing up monetary policy (the Fed and the money supply) with fiscal policy (Congress, taxes and spending).",
              "Thinking U.S. dollars are backed by gold today. They are fiat money.",
              "Thinking banks lend only their own money. They lend most of their customers' deposits."],
             [("What are the three functions of money?", "A medium of exchange (used to buy things), a unit of account (a way to measure value) and a store of value (it keeps value over time)."),
              ("What does the Federal Reserve do?", "It sets monetary policy, supervises banks, serves as a bank for banks and the government, and works to keep prices stable and employment high."),
              ("What is the FDIC?", "The Federal Deposit Insurance Corporation insures bank deposits, currently up to $250,000 per depositor per bank.")],
             [TERM("Money and banking terms", [
                 ("medium of exchange", "money used to buy goods and services"), ("unit of account", "money used to measure value"),
                 ("store of value", "money that keeps its value over time"), ("fiat money", "money with value because the government says so"),
                 ("commodity money", "money that has value as a good itself"), ("barter", "trading goods directly without money"),
                 ("interest", "the price paid for using borrowed money"), ("principal", "the original amount borrowed or saved"),
                 ("reserves", "deposits a bank keeps and does not lend"), ("collateral", "property pledged to secure a loan"),
                 ("credit union", "a bank owned by its members"), ("inflation", "a general rise in prices"),
                 ("liquidity", "how easily an asset becomes cash")]),
              TERM("The Federal Reserve", [
                  ("monetary policy", "the Fed's control of the money supply"), ("federal funds rate", "the rate banks charge each other overnight"),
                  ("discount rate", "the rate the Fed charges banks for loans"), ("reserve requirement", "the share of deposits banks must hold"),
                  ("open market operations", "the Fed buys or sells government bonds"), ("easy money policy", "lower rates to encourage borrowing"),
                  ("tight money policy", "higher rates to slow inflation"), ("Board of Governors", "the seven members who lead the Fed"),
                  ("Federal Open Market Committee", "the group that sets the Fed's rate target"), ("central bank", "a bank for banks and the government"),
                  ("FDIC", "insures deposits in member banks"), ("Federal Reserve districts", "the twelve regions of the Fed system")]),
              ("Qualities of good money", [
                  ("durability", "it lasts through many uses"), ("portability", "it is easy to carry"), ("divisibility", "it can be split into smaller amounts"),
                  ("uniformity", "every unit of the same value is alike"), ("limited supply", "it is scarce enough to keep its value"), ("acceptability", "people agree to take it in trade")],
               "Which description fits this quality of money: {k}?", "Which quality of money means this: {v}?")],
             ["Money is a medium of exchange, a unit of account and a store of value.",
              "U.S. dollars are fiat money.",
              "Banks earn profit from the difference between interest charged and paid.",
              "The Federal Reserve is the central bank of the United States.",
              "Raising interest rates is used to slow inflation.",
              "The FDIC insures bank deposits.",
              "Banks lend out part of their deposits and keep the rest as reserves.",
              "The Federal Reserve System has twelve regional banks.",
              "Barter is trading goods without using money."],
             [("U.S. dollars are backed by gold held at Fort Knox.", "The dollar is fiat money and has not been backed by gold since 1971."),
              ("The Federal Reserve sets income tax rates.", "Congress sets taxes; the Fed sets monetary policy."),
              ("Lowering interest rates is used to fight inflation.", "Raising rates fights inflation; lowering them encourages borrowing."),
              ("Banks keep every deposit in their vaults.", "Banks lend most deposits and keep a fraction as reserves."),
              ("Monetary policy is decided by Congress.", "Monetary policy is decided by the Federal Reserve."),
              ("A credit union is owned by the government.", "A credit union is owned by its members."),
              ("Portability means money can be divided into small parts.", "That is divisibility; portability means it is easy to carry."),
              ("Inflation means prices are falling.", "Inflation is a general rise in prices.")],
             "money and banking", calc)


def macro():
    def calc(R):
        k = R.choice(["ur", "infl", "gdp", "growth"])
        if k == "ur":
            lf, un = R.choice([(200, 10), (500, 20), (800, 48), (1000, 45), (400, 30), (250, 15)])
            return nq("A town has %d people in the labor force, and %d of them are unemployed. What is the unemployment rate?" % (lf, un), un / lf * 100,
                      [un / (lf - un) * 100, (lf - un) / lf * 100, un], "%", "Unemployment rate = unemployed ÷ labor force × 100 = %d ÷ %d × 100 = %s%%." % (un, lf, "{:g}".format(un / lf * 100)))
        if k == "infl":
            a, b = R.choice([(200, 210), (150, 156), (250, 260), (300, 309), (120, 126), (400, 412)])
            return nq("A price index rises from %d to %d in one year. What is the inflation rate?" % (a, b), (b - a) / a * 100,
                      [b - a, (b - a) / b * 100, b / a * 100], "%", "Inflation rate = (%d − %d) ÷ %d × 100 = %s%%." % (b, a, a, "{:g}".format(round((b - a) / a * 100, 2))))
        if k == "gdp":
            c, i, g, x = R.choice([(70, 18, 20, -8), (65, 20, 22, -7), (80, 15, 18, -13), (60, 25, 20, -5)])
            return nq("In a small economy, consumer spending is $%d billion, business investment $%d billion, government spending $%d billion and net exports −$%d billion. What is GDP?" % (c, i, g, -x),
                      c + i + g + x, [c + i + g - x, c + i + g, c], "billion dollars",
                      "GDP = C + I + G + (X − M) = %d + %d + %d − %d = $%d billion." % (c, i, g, -x, c + i + g + x))
        a = R.choice([400, 500, 800, 1000])
        p = R.choice([2, 3, 4, 5])
        return nq("Real GDP grows from $%d billion to $%d billion in a year. What is the growth rate?" % (a, a + a * p // 100), p,
                  [a * p // 100, p * 2, 100 - p], "%", "Growth = (%d − %d) ÷ %d × 100 = %d%%." % (a + a * p // 100, a, a, p))
    return E("E", "D2.Eco.8.9-12", "gdp-inflation-and-fiscal-policy", "GDP, Inflation, Unemployment and Fiscal Policy", "Macroeconomics",
             "Measuring the economy with GDP, the business cycle, unemployment and inflation, and how government uses taxes and spending in fiscal policy.",
             "GDP, the business cycle, kinds of unemployment, inflation and the CPI, taxes, the federal budget, deficits and fiscal policy",
             "Measuring and steadying the economy", "GDP measures the economy's output. Government uses taxes and spending (fiscal policy) to soften recessions and limit inflation.",
             "<p>Gross domestic product (GDP) is the market value of all final goods and services produced in a country in a year: GDP = consumer spending + investment + government spending + net exports. Real GDP adjusts for inflation. The business cycle moves through expansion, peak, contraction (recession) and trough.</p>"
             "<p>The unemployment rate is the share of the labor force without a job; types include frictional, structural, cyclical and seasonal. Inflation is a general rise in prices, measured by the Consumer Price Index. In a recession, government may cut taxes or spend more (expansionary fiscal policy); to fight inflation it may do the opposite. Spending more than revenue creates a deficit, which adds to the national debt.</p>",
             [("A town has 800 people in its labor force and 40 are unemployed. What is the unemployment rate?", ["Divide the unemployed by the labor force: 40 ÷ 800 = 0.05.", "Multiply by 100."], "5%"),
              ("What kind of fiscal policy would Congress use in a recession?", ["Spending rises or taxes are cut.", "People and businesses have more money to spend."], "Expansionary fiscal policy")],
             ["Counting everyone without a job as unemployed. Only people looking for work are counted.",
              "Mixing up the deficit (one year's shortfall) with the debt (the total owed).",
              "Counting used goods or parts in GDP. Only new final goods and services count."],
             [("What does GDP not count?", "Used goods, intermediate goods, unpaid work at home, illegal activity and financial transfers such as gifts."),
              ("What are the four types of unemployment?", "Frictional (between jobs), structural (skills no longer needed), cyclical (caused by recessions) and seasonal (work that changes with the seasons)."),
              ("What is the difference between a progressive and a regressive tax?", "A progressive tax takes a larger share of higher incomes; a regressive tax takes a larger share of lower incomes.")],
             [TERM("Key terms", [
                 ("gross domestic product", "the value of all final goods made in a year"), ("real GDP", "GDP adjusted for inflation"),
                 ("recession", "a decline in economic activity lasting months"), ("expansion", "a period when real GDP grows"),
                 ("inflation", "a general rise in prices"), ("deflation", "a general fall in prices"),
                 ("Consumer Price Index", "a measure of prices of common goods"), ("unemployment rate", "the share of the labor force without work"),
                 ("fiscal policy", "government use of taxes and spending"), ("budget deficit", "spending greater than revenue in a year"),
                 ("national debt", "the total amount the government owes"), ("stagflation", "high inflation with high unemployment"),
                 ("stimulus", "spending or tax cuts to boost the economy")]),
              ("Which kind of unemployment?", [
                  ("a graduate is searching for her first job", "frictional"), ("a worker quits to look for a better job", "frictional"),
                  ("a nurse moves to a new city and is job hunting", "frictional"), ("a typist loses work to computers", "structural"),
                  ("a coal miner's skills are no longer needed", "structural"), ("a factory closes as robots replace workers", "structural"),
                  ("workers are laid off during a recession", "cyclical"), ("car sales fall in a downturn and plants cut jobs", "cyclical"),
                  ("builders lose work as the economy slows", "cyclical"), ("a lifeguard has no work in winter", "seasonal"),
                  ("a ski instructor has no work in summer", "seasonal"), ("farm pickers are idle after the harvest", "seasonal")],
               "Which type of unemployment is this: {k}?", None),
              ("Taxes and fiscal policy", [
                  ("progressive tax", "takes a larger share of higher incomes"), ("regressive tax", "takes a larger share of lower incomes"),
                  ("proportional tax", "takes the same share of every income"), ("sales tax", "a tax on goods at the time of purchase"),
                  ("payroll tax", "a tax that funds Social Security and Medicare"), ("property tax", "a tax on land and buildings"),
                  ("expansionary fiscal policy", "more spending or lower taxes"), ("contractionary fiscal policy", "less spending or higher taxes"),
                  ("balanced budget", "spending equals revenue"), ("entitlement", "a benefit owed to all who qualify"),
                  ("tariff", "a tax on imported goods"), ("excise tax", "a tax on specific goods such as gasoline")],
               "Which description fits {k}?", "Which term matches this: {v}?")],
             ["GDP measures the value of final goods and services produced in a year.",
              "Real GDP is adjusted for inflation.",
              "A recession is a period of falling economic activity.",
              "The Consumer Price Index is used to measure inflation.",
              "Cyclical unemployment rises during recessions.",
              "A budget deficit happens when spending is greater than revenue.",
              "Expansionary fiscal policy can include tax cuts.",
              "The federal income tax is a progressive tax.",
              "Fiscal policy is decided by Congress and the president."],
             [("GDP includes the sale of used cars.", "Used goods were counted when first made, so they are not in GDP."),
              ("Deflation is a general rise in prices.", "Deflation is a general fall in prices."),
              ("The national debt and the yearly deficit are the same thing.", "The deficit is one year's shortfall; the debt is the total owed."),
              ("A ski instructor out of work in summer is cyclically unemployed.", "That is seasonal unemployment."),
              ("A regressive tax takes a larger share of high incomes.", "A regressive tax takes a larger share of low incomes."),
              ("Fiscal policy is set by the Federal Reserve.", "The Fed sets monetary policy; fiscal policy is taxes and spending."),
              ("People who stopped looking for work count as unemployed.", "Only people looking for work are counted as unemployed."),
              ("Contractionary fiscal policy raises government spending.", "Contractionary policy cuts spending or raises taxes.")],
             "the national economy", calc)


def personal():
    def calc(R):
        k = R.choice(["compound", "budget", "net", "unit"])
        if k == "compound":
            P, r = R.choice([1000, 2000, 5000]), R.choice([5, 10])
            v = P * (1 + r / 100) ** 2
            return nq("You invest $%s at %d%% interest compounded once a year. How much will you have after 2 years?" % ("{:,}".format(P), r), round(v, 2),
                      [P * (1 + 2 * r / 100), P * r / 100 * 2, P * (1 + r / 100)], "dollars",
                      "Year 1: $%s × 1.%02d; year 2: multiply again. Total = $%s." % ("{:,}".format(P), r, "{:,.2f}".format(v).rstrip("0").rstrip(".")))
        if k == "budget":
            inc = R.choice([2400, 3000, 3600, 4200])
            p = R.choice([10, 15, 20, 25, 30])
            return nq("Sam's monthly take-home pay is $%s. He wants to save %d%% of it. How much should he save each month?" % ("{:,}".format(inc), p), inc * p / 100,
                      [inc / p, inc - inc * p / 100, p * 10], "dollars", "%d%% of $%s = $%s." % (p, "{:,}".format(inc), "{:,}".format(int(inc * p / 100))))
        if k == "net":
            a, d = R.choice([(15000, 4000), (22000, 9000), (8000, 2500), (40000, 18000)])
            return nq("Lee has assets worth $%s and debts of $%s. What is Lee's net worth?" % ("{:,}".format(a), "{:,}".format(d)), a - d,
                      [a + d, a, d], "dollars", "Net worth = assets − liabilities = $%s − $%s = $%s." % ("{:,}".format(a), "{:,}".format(d), "{:,}".format(a - d)))
        a, na, b, nb = R.choice([(3, 12, 5, 24), (4, 16, 7, 32), (2, 10, 3, 18), (6, 20, 9, 36)])
        ua, ub = a / na, b / nb
        best = "the %d-ounce box" % (na if ua < ub else nb)
        return it("A %d-ounce box of cereal costs $%d and a %d-ounce box costs $%d. Which is the better buy per ounce?" % (na, a, nb, b),
                  best, ["the %d-ounce box" % (nb if ua < ub else na), "they cost the same per ounce", "the box with the lower total price"],
                  "Unit prices: $%d ÷ %d = $%.3f and $%d ÷ %d = $%.3f per ounce, so %s is cheaper per ounce." % (a, na, ua, b, nb, ub, best))
    return E("E", "D2.Eco.2.9-12", "personal-finance", "Personal Finance", "Personal Finance",
             "Earning income, budgeting, saving and investing, compound interest, credit and debt, insurance, taxes on paychecks and protecting your identity.",
             "income and paychecks, budgeting, saving and compound interest, investing, credit scores, loans, insurance and fraud",
             "Earn, spend, save, invest, protect", "Make a budget, save regularly, borrow carefully and invest early. Compound interest makes money grow faster over time.",
             "<p>Gross pay is earnings before deductions; net (take-home) pay is what is left after taxes and other deductions. A budget compares income with expenses so you can plan spending and saving. An emergency fund should cover several months of expenses.</p>"
             "<p>Compound interest pays interest on earlier interest, so saving early helps. Stocks offer higher possible returns with more risk; bonds and savings accounts are safer. Credit cards and loans charge interest; paying on time builds a good credit score. Insurance protects against large losses, and guarding personal data helps prevent identity theft.</p>",
             [("Why is starting to save at 20 better than at 30?", ["Money saved earlier earns interest for more years.", "With compounding, the interest itself earns interest."], "Compound interest has more time to work"),
              ("A paycheck shows $1,500 gross pay and $1,180 net pay. What explains the difference?", ["Taxes such as federal income tax and FICA are withheld.", "Other deductions may include health insurance."], "Taxes and other deductions")],
             ["Mixing up gross pay (before deductions) with net pay (take-home pay).",
              "Thinking a credit card limit is extra money. It is borrowed money that must be repaid with interest.",
              "Putting all savings in one investment. Diversifying spreads out the risk."],
             [("What is compound interest?", "Interest earned on both the original amount and on the interest already added, so savings grow faster over time."),
              ("What affects a credit score?", "Paying bills on time, how much of your available credit you use, the length of your credit history, new credit and the types of credit you have."),
              ("What is diversification?", "Spreading money across different investments so that a loss in one does not wipe out your savings.")],
             [TERM("Key terms", [
                 ("gross pay", "earnings before any deductions"), ("net pay", "take-home pay after deductions"),
                 ("budget", "a plan for income and spending"), ("emergency fund", "savings kept for unexpected costs"),
                 ("compound interest", "interest earned on earlier interest"), ("diversification", "spreading money across investments"),
                 ("credit score", "a number showing how reliably you repay debt"), ("annual percentage rate", "the yearly cost of borrowing"),
                 ("premium", "the regular payment for insurance"), ("deductible", "what you pay before insurance pays"),
                 ("net worth", "assets minus liabilities"), ("identity theft", "using someone's personal data to commit fraud"),
                 ("401(k)", "a retirement savings plan through an employer")]),
              ("Saving, investing and borrowing", [
                  ("savings account", "safe, but earns low interest"), ("certificate of deposit", "higher interest if money is left for a set time"),
                  ("stock", "ownership with higher risk and possible reward"), ("bond", "a loan to a company or government that pays interest"),
                  ("mutual fund", "pools money to buy many investments"), ("index fund", "tracks a whole market index at low cost"),
                  ("credit card", "borrowing up to a limit with interest"), ("debit card", "spends money directly from your account"),
                  ("mortgage", "a long-term loan to buy a home"), ("student loan", "borrowing to pay for education"),
                  ("payday loan", "a short loan with very high fees"), ("Roth IRA", "retirement savings that grow tax-free")],
               "Which description fits {k}?", "Which choice matches this: {v}?"),
              ("Needs or wants?", [
                  ("rent for an apartment", "a need"), ("groceries for the week", "a need"), ("a bus pass to get to work", "a need"),
                  ("medicine your doctor prescribed", "a need"), ("electricity for your home", "a need"), ("a winter coat in a cold city", "a need"),
                  ("a new video game", "a want"), ("concert tickets", "a want"), ("a second pair of designer shoes", "a want"),
                  ("dinner at an expensive restaurant", "a want"), ("a premium streaming service", "a want"), ("the newest phone when yours works", "a want")],
               "In a budget, is this a need or a want: {k}?", None, ("a fixed asset", "a liability"))],
             ["Net pay is the amount left after taxes and deductions.",
              "Compound interest earns interest on earlier interest.",
              "Starting to save early lets compound interest work longer.",
              "Paying bills on time helps build a good credit score.",
              "Diversification spreads investment risk.",
              "Stocks usually carry more risk than savings accounts.",
              "An insurance deductible is paid before the insurer pays.",
              "Net worth equals assets minus liabilities.",
              "Payday loans charge very high fees."],
             [("Gross pay is the amount you take home.", "Gross pay is before deductions; net pay is take-home pay."),
              ("A credit card limit is free money you never repay.", "Credit card spending is borrowed and must be repaid with interest."),
              ("Simple interest grows faster than compound interest.", "Compound interest grows faster because interest earns interest."),
              ("A debit card borrows money from the bank.", "A debit card spends money already in your account."),
              ("Putting all your money in one stock lowers risk.", "Diversifying across many investments lowers risk."),
              ("An insurance premium is paid only after an accident.", "The premium is the regular payment for coverage."),
              ("Savings accounts usually pay higher returns than stocks over time.", "Stocks have higher possible returns, with more risk."),
              ("Net worth equals income minus expenses.", "Net worth equals assets minus liabilities.")],
             "personal finance", calc)
