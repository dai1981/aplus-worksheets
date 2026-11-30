# -*- coding: utf-8 -*-
"""
Reading passages (original texts) for English as a foreign language.
(from level, to level, title, text, [(question, answer, [3 wrong answers])])
level = school year (7–10). Questions in English, answers short.
"""

PASSAGES = [
    (7, 8, "A new school",
     "Last September Mia moved from Hamburg to Manchester with her parents. On her first day at her new school she felt very nervous because "
     "her English wasn’t perfect. Her teacher asked a girl called Priya to show Mia around. Priya was really friendly and helped her find "
     "the classrooms. At lunchtime they sat together in the canteen and talked about music. After a few weeks Mia joined the school choir. "
     "Now she has a lot of friends and she even dreams in English.",
     [("Where did Mia live before?", "In Hamburg.", ["In Manchester.", "In London.", "In Berlin."]),
      ("Why was Mia nervous?", "Her English wasn’t perfect.", ["She didn’t like the teacher.", "She was late.", "She had no school bag."]),
      ("Who showed Mia around?", "A girl called Priya.", ["Her teacher.", "Her parents.", "A boy from the choir."]),
      ("What did the girls talk about at lunch?", "Music.", ["Football.", "Homework.", "Hamburg."]),
      ("What did Mia join?", "The school choir.", ["A football team.", "A drama club.", "A chess club."])]),
    (7, 8, "The school trip",
     "In June Class 7B went on a trip to York. They took the train at seven o’clock in the morning and arrived two hours later. First they "
     "visited the Viking museum, where they learned how people lived more than a thousand years ago. After lunch they walked along the old "
     "city walls. It started to rain, but nobody minded. On the way home Josh fell asleep on the train, and his friends took a funny photo of him.",
     [("When did the class go to York?", "In June.", ["In July.", "In September.", "In May."]),
      ("How long was the train journey?", "Two hours.", ["One hour.", "Three hours.", "Seven hours."]),
      ("What did they visit first?", "The Viking museum.", ["The city walls.", "A castle.", "A football stadium."]),
      ("What happened when they walked on the walls?", "It started to rain.", ["Josh got lost.", "They saw a Viking.", "The walls were closed."]),
      ("What did Josh’s friends do on the train?", "They took a funny photo of him.", ["They woke him up.", "They sang a song.", "They ate his lunch."])]),
    (7, 8, "Lucky the dog",
     "Ben always wanted a dog, but his parents said a dog was too much work. One Saturday Ben and his mum went to an animal shelter to help. "
     "There Ben met a small brown dog with one white ear. The dog followed him everywhere. ‘He likes you,’ said the woman from the shelter. "
     "Two weeks later the dog moved in with Ben’s family. Ben called him Lucky. Now Ben gets up early every morning to walk Lucky before school.",
     [("Why didn’t Ben’s parents want a dog?", "They thought it was too much work.", ["They didn’t like dogs.", "Their flat was too small.", "Ben was too young."]),
      ("Why did Ben and his mum go to the shelter?", "To help.", ["To buy food.", "To find a cat.", "To visit a friend."]),
      ("What did the dog look like?", "Small and brown with one white ear.", ["Big and black.", "White with brown ears.", "Small and grey."]),
      ("When did Lucky move in?", "Two weeks later.", ["The same day.", "A year later.", "The next morning."]),
      ("What does Ben do every morning now?", "He walks Lucky.", ["He feeds the cats.", "He goes to the shelter.", "He sleeps late."])]),
    (7, 9, "Football in the rain",
     "Our team, the Riverside Rockets, had to win the last match of the season. It was raining heavily and the pitch was very muddy. After "
     "twenty minutes the other team scored. At half-time our coach told us not to give up. In the second half Sara scored two goals, and in "
     "the last minute I scored the third. We won 3–1! We were all dirty and wet, but nobody cared. We had won the cup for the first time.",
     [("What was the weather like?", "It was raining heavily.", ["It was sunny.", "It was snowing.", "It was windy but dry."]),
      ("Who scored first?", "The other team.", ["Sara.", "The writer.", "The coach."]),
      ("What did the coach say at half-time?", "Not to give up.", ["To go home.", "To play more slowly.", "To change their shoes."]),
      ("How many goals did Sara score?", "Two.", ["One.", "Three.", "None."]),
      ("What was special about the win?", "They won the cup for the first time.", ["They won 5–0.", "They played in a new stadium.", "Sara was the new coach."])]),
    (8, 9, "Too much screen time?",
     "A survey at Greenfield School asked 300 students how much time they spend on their phones. Most of them said they use their phones "
     "for more than three hours a day, mainly for social media and games. Many students admitted that they often check their phones late at "
     "night and feel tired in the morning. After the survey the school started a ‘phone-free Friday’. On Fridays students leave their phones "
     "in their lockers. At first many complained, but now a lot of them say they talk more with their friends at break.",
     [("How many students took part in the survey?", "300.", ["30.", "3,000.", "130."]),
      ("What do most students use their phones for?", "Social media and games.", ["Homework.", "Phone calls.", "Taking photos of the school."]),
      ("Why do many students feel tired in the morning?", "They check their phones late at night.", ["They get up too early.", "They do sport before school.", "They walk to school."]),
      ("What happens on ‘phone-free Friday’?", "Students leave their phones in their lockers.", ["There are no lessons.", "Teachers can’t use phones.", "Students get new phones."]),
      ("What is the result now?", "Many students talk more with their friends at break.", ["Nobody likes the idea.", "Students sleep in class.", "The school has stopped the idea."])]),
    (8, 9, "The young inventor",
     "When Ava was twelve, she noticed that her grandfather often forgot to drink enough water. So she built a small device that she put "
     "on his glass. It lit up and beeped every hour if he hadn’t drunk anything. Ava used parts from an old toy and a cheap computer board. "
     "She entered her invention in a national science competition and won second prize. Today several care homes are testing her device.",
     [("What was Ava’s grandfather’s problem?", "He forgot to drink enough water.", ["He couldn’t see well.", "He lost his glasses.", "He didn’t sleep well."]),
      ("What did the device do?", "It lit up and beeped every hour.", ["It filled the glass.", "It phoned Ava.", "It played music."]),
      ("What did Ava use to build it?", "Parts from an old toy and a cheap computer board.", ["A new smartphone.", "Her grandfather’s watch.", "Expensive tools from a shop."]),
      ("What prize did she win?", "Second prize.", ["First prize.", "Third prize.", "No prize."]),
      ("Who is testing the device now?", "Several care homes.", ["Her school.", "A big phone company.", "Her grandfather’s friends."])]),
    (8, 10, "Plastic in the sea",
     "Every year millions of tonnes of plastic end up in the oceans. Much of it comes from rivers that carry rubbish from towns to the sea. "
     "Sea animals often mistake plastic bags for food. Turtles, for example, think they are jellyfish. Tiny pieces of plastic, called "
     "microplastics, have even been found in fish that people eat. To reduce the problem, many countries have banned single-use plastic bags, "
     "and volunteers regularly clean beaches. Scientists say that using less plastic in the first place is the most important step.",
     [("Where does much of the plastic in the sea come from?", "From rivers that carry rubbish from towns.", ["From ships only.", "From fish farms.", "From the sky."]),
      ("Why do turtles eat plastic bags?", "They think they are jellyfish.", ["They like the colour.", "They are very hungry.", "They use them for nests."]),
      ("What are microplastics?", "Tiny pieces of plastic.", ["A kind of jellyfish.", "Big plastic bottles.", "A new type of bag."]),
      ("What have many countries done?", "They have banned single-use plastic bags.", ["They have closed their beaches.", "They have stopped fishing.", "They have built plastic islands."]),
      ("What is the most important step, according to scientists?", "Using less plastic in the first place.", ["Cleaning beaches.", "Eating less fish.", "Building more rivers."])]),
    (9, 10, "The Titanic",
     "The Titanic left Southampton on 10 April 1912 on its first journey to New York. People said the huge ship was unsinkable. On the night "
     "of 14 April it hit an iceberg in the North Atlantic. Water came in quickly, and less than three hours later the ship sank. There were "
     "not enough lifeboats for everyone on board, and more than 1,500 people died. After the disaster, new rules said that every ship must "
     "carry enough lifeboats for all passengers.",
     [("Where did the Titanic start its journey?", "In Southampton.", ["In New York.", "In Liverpool.", "In Belfast."]),
      ("What did people say about the ship?", "That it was unsinkable.", ["That it was too small.", "That it was very slow.", "That it was dangerous."]),
      ("What did the ship hit?", "An iceberg.", ["Another ship.", "A rock.", "A whale."]),
      ("Why did so many people die?", "There were not enough lifeboats.", ["The ship sank in a minute.", "Nobody saw the iceberg.", "The water was warm."]),
      ("What changed after the disaster?", "Ships had to carry enough lifeboats for everyone.", ["Ships were not allowed to go to New York.", "All ships became smaller.", "Nobody travelled by ship."])]),
    (9, 10, "Working part-time",
     "In Britain many teenagers have a part-time job. Sixteen-year-old Oliver works at a supermarket every Saturday from eight until two. "
     "He fills the shelves and sometimes helps customers find products. He earns about £50 a day. ‘I’m saving for a car,’ he says. "
     "His parents think the job teaches him to be responsible, but they also worry because he sometimes has less time for schoolwork. "
     "Oliver says he has learned to plan his week better.",
     [("When does Oliver work?", "Every Saturday from eight until two.", ["Every evening after school.", "On Sundays.", "In the holidays only."]),
      ("What does he do at work?", "He fills the shelves and helps customers.", ["He works at the till all day.", "He drives a delivery van.", "He cleans cars."]),
      ("Why is he saving money?", "He wants to buy a car.", ["He wants to go on holiday.", "He wants a new phone.", "He wants to help his parents."]),
      ("What do his parents worry about?", "He has less time for schoolwork.", ["He earns too little.", "He works too far away.", "He doesn’t like his boss."]),
      ("What has Oliver learned?", "To plan his week better.", ["To drive a car.", "To cook.", "To speak Spanish."])]),
    (9, 10, "Volunteering",
     "Every summer hundreds of young people in Scotland help to protect nature as volunteers. They build paths in the mountains, plant trees "
     "and count birds. Fifteen-year-old Isla spent two weeks on a small island where she helped scientists study puffins. ‘We got up at five "
     "every day, and it was often cold and windy,’ she says. ‘But I learned so much, and I made friends from all over the country.’ Isla now "
     "wants to study biology at university.",
     [("What do the volunteers do?", "They build paths, plant trees and count birds.", ["They sell food to tourists.", "They work in hotels.", "They clean cars."]),
      ("How long did Isla stay on the island?", "Two weeks.", ["Two days.", "Two months.", "The whole summer."]),
      ("What did Isla help to study?", "Puffins.", ["Whales.", "Trees.", "Fish."]),
      ("What was the weather often like?", "Cold and windy.", ["Hot and sunny.", "Warm and wet.", "Calm and dry."]),
      ("What does Isla want to do in the future?", "Study biology at university.", ["Live on the island.", "Become a tour guide.", "Work in a café."])]),
    (9, 10, "Online friends",
     "Many teenagers today have friends they have never met in real life. They play games together, chat and share videos. For some young "
     "people, especially those who feel lonely at school, these online friendships are very important. However, experts warn that people "
     "online are not always who they say they are. They advise teenagers never to share their address or passwords and to tell an adult "
     "if someone makes them feel uncomfortable.",
     [("What do online friends do together?", "They play games, chat and share videos.", ["They go to the same school.", "They meet every weekend.", "They write letters."]),
      ("Who are online friendships especially important for?", "Young people who feel lonely at school.", ["Teachers.", "Parents.", "Very popular students."]),
      ("What do experts warn about?", "People online are not always who they say they are.", ["Games are too expensive.", "Videos are too long.", "Chatting is boring."]),
      ("What should teenagers never share?", "Their address or passwords.", ["Their favourite games.", "Their opinions.", "Funny videos."]),
      ("What should they do if someone makes them uncomfortable?", "Tell an adult.", ["Send a photo.", "Answer quickly.", "Change their name."])]),
    (10, 10, "Should school start later?",
     "Scientists say that teenagers’ body clocks are different from adults’. Most teenagers do not feel sleepy until about eleven at night, "
     "so they find it hard to get up early. Some schools in the USA and Britain have tried starting lessons at ten instead of half past eight. "
     "In these schools, students were less tired, and their exam results improved. Critics, however, point out that a later start makes the "
     "day longer and causes problems for parents who have to go to work.",
     [("Why do teenagers find it hard to get up early?", "Their body clocks are different from adults’.", ["They eat too much.", "They are lazy.", "Their schools are too far away."]),
      ("When do most teenagers start to feel sleepy?", "At about eleven at night.", ["At about eight in the evening.", "Right after school.", "At about two in the morning."]),
      ("When did lessons start in the test schools?", "At ten.", ["At half past eight.", "At seven.", "At twelve."]),
      ("What happened in these schools?", "Students were less tired and got better results.", ["Students came later and later.", "The results got worse.", "Teachers left the schools."]),
      ("What problem do critics mention?", "It causes problems for working parents.", ["Students sleep in class.", "There are no buses.", "It is too expensive."])]),
    (10, 10, "Fast fashion",
     "Clothes have never been as cheap as they are today. Big companies produce new collections every few weeks, and many people buy clothes "
     "they wear only a few times. This ‘fast fashion’ has a high price for the environment. Producing one pair of jeans can use several "
     "thousand litres of water, and many workers in factories earn very little. More and more young people are now buying second-hand "
     "clothes, repairing old ones or swapping them with friends.",
     [("How often do big companies produce new collections?", "Every few weeks.", ["Once a year.", "Every few years.", "Twice a year."]),
      ("What is a problem with fast fashion?", "It has a high price for the environment.", ["The clothes are too expensive.", "There are too few shops.", "Nobody likes new clothes."]),
      ("How much water can one pair of jeans need?", "Several thousand litres.", ["A few litres.", "About ten litres.", "No water at all."]),
      ("What is said about factory workers?", "Many earn very little.", ["They earn a lot.", "They work only a few hours.", "They are all robots."]),
      ("What are more young people doing now?", "Buying second-hand clothes and swapping them.", ["Buying more new clothes.", "Making jeans at home.", "Working in factories."])]),
    (9, 10, "A gap year in New Zealand",
     "After finishing school, Jonas decided not to go to university straight away. Instead he spent a year in New Zealand. For the first three "
     "months he worked on a farm near Christchurch, where he had to get up at five o’clock to help milk the cows. Later he travelled around the "
     "North Island by bus and stayed in cheap hostels. ‘The most difficult thing was being so far away from my family,’ he says, ‘but I learned "
     "to solve problems on my own.’ Now Jonas is studying engineering in Munich, and he says the year abroad made him more confident.",
     [("What did Jonas do instead of going to university straight away?", "He spent a year in New Zealand.", ["He worked in Munich.", "He studied in Christchurch.", "He stayed at home."]),
      ("Where did he work first?", "On a farm near Christchurch.", ["In a hostel.", "In a bus company.", "In a school."]),
      ("Why did he have to get up at five o’clock?", "To help milk the cows.", ["To catch the bus.", "To study.", "To call his family."]),
      ("What was the most difficult thing for him?", "Being far away from his family.", ["Getting up early.", "Speaking English.", "Finding a hostel."]),
      ("How did the year change him?", "It made him more confident.", ["It made him want to be a farmer.", "It made him homesick for ever.", "It made him leave university."])]),
    (9, 10, "The power of one vote",
     "In many countries, young people don’t vote as often as older people. At Lindenfeld School, students wanted to change that. They organised "
     "a mock election before the real one: every student could vote for one of five parties. Before the vote, students from Year 11 interviewed "
     "local politicians and posted the videos on the school website. More than 80 per cent of the students took part. ‘Many of us realised that "
     "decisions about schools, transport and the environment affect us directly,’ said Lea, one of the organisers.",
     [("What problem does the text describe?", "Young people don’t vote as often as older people.", ["Schools have no websites.", "Politicians don’t visit schools.", "Older people don’t vote."]),
      ("What did the students organise?", "A mock election.", ["A protest.", "A real election.", "A school party."]),
      ("What did the Year 11 students do?", "They interviewed local politicians.", ["They counted the votes.", "They started a party.", "They wrote a newspaper."]),
      ("How many students took part?", "More than 80 per cent.", ["Exactly 50 per cent.", "Less than 20 per cent.", "Only Year 11."]),
      ("What did many students realise?", "Political decisions affect them directly.", ["Voting is a waste of time.", "Politicians are always right.", "Transport is not important."])]),
    (9, 10, "Can robots be our friends?",
     "In Japan, some care homes use small robots that look like seals. The robots move their heads and make soft noises when people touch them. "
     "Many old people who live alone feel calmer and less lonely when they hold one. However, some experts are worried. They say that robots "
     "cannot replace real human contact and that care workers might have less time for the people they look after. Most researchers agree "
     "that robots can help, but only if they are used together with people, not instead of them.",
     [("What do the robots in the care homes look like?", "Seals.", ["Dogs.", "Humans.", "Cats."]),
      ("How do many old people feel when they hold a robot?", "Calmer and less lonely.", ["Afraid.", "Bored.", "More tired."]),
      ("Why are some experts worried?", "Robots cannot replace real human contact.", ["The robots are too loud.", "The robots are too expensive.", "Old people break the robots."]),
      ("What might care workers have less of?", "Time for the people they look after.", ["Money.", "Robots.", "Holidays."]),
      ("What do most researchers agree on?", "Robots can help if they are used together with people.", ["Robots should replace care workers.", "Robots are dangerous.", "Robots don’t help at all."])]),
    (9, 10, "A job interview",
     "Last month Emma applied for a summer job at a café by the sea. In the interview the manager asked her why she wanted the job and what "
     "experience she had. Emma explained that she had helped at her uncle’s restaurant every weekend for a year. She also said she was good at "
     "working in a team and could speak German and English. The manager liked her answers but was worried because Emma had no experience with "
     "the coffee machine. A week later Emma got a phone call: she had got the job, and the training would start in June.",
     [("What kind of job did Emma apply for?", "A summer job at a café.", ["A job in her uncle’s restaurant.", "A job in a shop.", "A full-time job in an office."]),
      ("What experience did she have?", "She had helped at her uncle’s restaurant.", ["She had worked at the café before.", "She had worked in a hotel.", "She had none."]),
      ("Which languages can Emma speak?", "German and English.", ["Only English.", "French and English.", "Spanish and German."]),
      ("Why was the manager worried?", "She had no experience with the coffee machine.", ["She was too young.", "She couldn’t work in a team.", "She lived too far away."]),
      ("When would the training start?", "In June.", ["In May.", "The next day.", "In September."])]),
    (10, 10, "Fake news",
     "A photo of a shark swimming on a flooded motorway appears online after almost every big storm. Thousands of people share it, although it "
     "is fake. Researchers have found that false stories spread faster on social media than true ones, often because they are surprising or "
     "make people angry. Before you share something, experts suggest asking three questions: Who has published it? Do other reliable sources "
     "report the same thing? Is the photo old or edited? A few seconds of checking can stop a lie from travelling around the world.",
     [("What does the photo in the text show?", "A shark on a flooded motorway.", ["A storm at sea.", "A real shark attack.", "A flooded school."]),
      ("What have researchers found?", "False stories spread faster than true ones.", ["True stories spread faster.", "Nobody shares false stories.", "Sharks often swim on roads."]),
      ("Why do false stories spread fast?", "They are surprising or make people angry.", ["They are always true.", "They are very long.", "They are written by experts."]),
      ("How many questions do experts suggest asking?", "Three.", ["Two.", "Five.", "One."]),
      ("What is the main message of the text?", "Check information before you share it.", ["Never use social media.", "Storms are dangerous.", "All photos online are fake."])]),
    (10, 10, "Four-day school week?",
     "Some schools in the United States have introduced a four-day week to save money on buses and heating. Students have longer school days "
     "from Monday to Thursday and stay at home on Fridays. Supporters say that teachers are less stressed and that students can use Fridays for "
     "sport, part-time jobs or extra help. Critics point out that working parents have to find childcare on Fridays and that younger children "
     "find the long days very tiring. Studies so far show that results in tests stay about the same, so the debate continues.",
     [("Why have some schools introduced a four-day week?", "To save money on buses and heating.", ["Because students asked for it.", "To give teachers a higher salary.", "Because of bad weather."]),
      ("What happens from Monday to Thursday?", "Students have longer school days.", ["Students stay at home.", "There are no lessons.", "Students only do sport."]),
      ("What can students do on Fridays, according to supporters?", "Sport, part-time jobs or get extra help.", ["Go on school trips.", "Sleep all day.", "Take exams."]),
      ("What problem do critics mention?", "Working parents need childcare on Fridays.", ["Teachers get bored.", "Buses are too expensive.", "Students learn too much."]),
      ("What do studies show so far?", "Test results stay about the same.", ["Results get much better.", "Results get much worse.", "Nobody has studied it."])]),
    (11, 13, "The four-day week",
     "When a software company in Leeds introduced a four-day week, many managers expected productivity to fall. A year later, the opposite had happened: "
     "the staff produced slightly more work in four days than they had previously done in five, and the number of sick days had fallen by a third. "
     "Researchers explain this partly by the fact that tired employees make more mistakes, and partly by the fact that meetings became shorter once "
     "time was scarce. Critics, however, point out that the model does not suit every sector. A hospital or a bus company cannot simply close on Fridays, "
     "and in such jobs a shorter week would mean hiring more staff. Supporters reply that the real question is not whether everyone can work four days, "
     "but whether we measure work by the hours people spend at their desks or by what they actually achieve.",
     [("What did many managers expect at first?", "That productivity would fall.", ["That sick days would rise.", "That the staff would leave.", "That meetings would get longer."]),
      ("What happened to the number of sick days?", "It fell by a third.", ["It doubled.", "It stayed the same.", "It rose slightly."]),
      ("Why did meetings become shorter?", "Because time was scarce.", ["Because the managers asked for it.", "Because fewer people came.", "Because they were held online."]),
      ("What problem do critics point out?", "Some sectors, such as hospitals, cannot close on one day.", ["Employees work less.", "Software companies lose money.", "Staff get bored on Fridays."]),
      ("What is the main point of the supporters’ reply?", "Work should be measured by results rather than hours.", ["Everyone should work four days.", "Hospitals should close on Fridays.", "More staff should be hired everywhere."])]),
    (11, 13, "Dying languages",
     "Of the roughly 7,000 languages spoken today, linguists estimate that almost half could disappear by the end of the century. A language rarely dies "
     "because it is banned; far more often, parents simply stop passing it on, believing that their children will have better chances if they speak "
     "the language of the majority. When the last fluent speaker dies, more than a set of words is lost: knowledge of local plants, stories and ways of "
     "seeing the world often vanishes with it. Yet the picture is not entirely bleak. Welsh, once in steep decline, is now taught in every school in Wales, "
     "and Hawaiian has been revived through ‘language nests’ in which small children are cared for entirely in the language. Such projects show that a "
     "language can survive, but only if a community decides that it is worth the effort.",
     [("How many of today’s languages could disappear by 2100?", "Almost half.", ["About a tenth.", "All but 7,000.", "Nearly all of them."]),
      ("According to the text, why do languages usually die?", "Parents stop passing them on to their children.", ["Governments ban them.", "They have too few words.", "Linguists stop studying them."]),
      ("What else is lost when a language dies?", "Knowledge about plants, stories and ways of seeing the world.", ["Only a set of words.", "The language of the majority.", "Schools and teachers."]),
      ("What are ‘language nests’?", "Places where small children are cared for entirely in the language.", ["Schools for old speakers.", "Websites with dictionaries.", "Nature reserves in Hawaii."]),
      ("What condition for survival does the writer mention?", "A community must decide the language is worth the effort.", ["The language must be banned.", "Every school must teach English.", "Linguists must write a dictionary."])]),
    (11, 13, "Microplastics everywhere",
     "Microplastics – pieces of plastic smaller than five millimetres – have now been found almost everywhere scientists have looked, from the deepest "
     "ocean trenches to fresh snow in the Alps and even human blood. Some come from larger objects that slowly break apart; others are released every "
     "time synthetic clothes are washed or car tyres wear down on the road. What these particles do to our health is still uncertain, and researchers "
     "are careful not to exaggerate the risks. Nevertheless, many argue that waiting for complete proof would be unwise, since plastic that has entered "
     "the environment can hardly be removed. Filters for washing machines, tyres that wear down more slowly and a sharp reduction in single-use packaging "
     "are among the measures that have been proposed.",
     [("How are microplastics defined in the text?", "Pieces of plastic smaller than five millimetres.", ["Plastic bags in the ocean.", "Plastic found only in the Alps.", "Chemicals in human blood."]),
      ("Which of these is named as a source of microplastics?", "Washing synthetic clothes.", ["Burning wood.", "Melting snow.", "Drinking tap water."]),
      ("What does the text say about the health effects?", "They are still uncertain.", ["They have been proved to be harmless.", "They are known to be deadly.", "They only affect fish."]),
      ("Why do many argue against waiting for complete proof?", "Plastic in the environment can hardly be removed.", ["Proof will never be possible.", "Plastic is getting cheaper.", "Scientists exaggerate the risks."]),
      ("Which measure is proposed?", "Filters for washing machines.", ["Banning cars completely.", "Cleaning the ocean trenches.", "Making clothes from more plastic."])]),
    (11, 13, "A review: ‘The Glass City’",
     "In her second novel, ‘The Glass City’, the author imagines a future in which every citizen’s mood is measured by tiny sensors and published on "
     "giant screens. Those who appear unhappy for too long are quietly sent to ‘rest centres’. The heroine, a young engineer called Ines, helps to "
     "maintain the system until she discovers that her own brother has disappeared into one of these centres. What makes the novel so unsettling is not "
     "its technology, which is described only briefly, but how willingly the citizens accept being watched, as long as the streets are clean and the trains "
     "run on time. The ending is perhaps a little rushed, yet the book raises an uncomfortable question that stays with the reader: how much freedom "
     "would we give up in exchange for comfort?",
     [("What kind of book is ‘The Glass City’?", "A novel set in the future.", ["A history of engineering.", "A travel guide.", "A biography of an engineer."]),
      ("What happens to people who seem unhappy for too long?", "They are sent to ‘rest centres’.", ["They are given new jobs.", "They are shown on television.", "They are allowed to leave the city."]),
      ("What makes Ines question the system?", "Her brother disappears into a rest centre.", ["She loses her job.", "The screens stop working.", "She becomes unhappy herself."]),
      ("According to the reviewer, what is most unsettling about the novel?", "How willingly the citizens accept being watched.", ["The detailed technology.", "The violence in the streets.", "The long ending."]),
      ("What criticism does the reviewer make?", "The ending is a little rushed.", ["The heroine is boring.", "The book is too long.", "The question is too easy."])]),
    (11, 13, "The gig economy",
     "Delivery riders, taxi drivers who work through apps and freelance designers who find clients online are all part of what is known as the gig "
     "economy. For many, its main attraction is flexibility: they can decide when and how much to work, which suits students and parents in particular. "
     "However, gig workers are usually classed as self-employed, which means that they often receive no sick pay, no paid holidays and no pension "
     "contributions from the companies they work for. Courts in several countries have recently ruled that some platforms must treat their drivers "
     "as employees. The companies warn that this could lead to higher prices and fewer jobs, while trade unions argue that a fair wage should not depend "
     "on the type of contract.",
     [("Which group is said to benefit most from the flexibility?", "Students and parents.", ["Older workers.", "Company managers.", "Trade unions."]),
      ("Why do gig workers often get no sick pay?", "They are usually classed as self-employed.", ["They work too few hours.", "They are students.", "They live abroad."]),
      ("What have courts in several countries decided?", "Some platforms must treat drivers as employees.", ["Gig work must be banned.", "Prices must fall.", "Drivers must join a union."]),
      ("What do the companies warn about?", "Higher prices and fewer jobs.", ["More accidents.", "Lower wages for managers.", "Fewer apps."]),
      ("What is the trade unions’ position?", "A fair wage should not depend on the type of contract.", ["Everyone should be self-employed.", "Platforms should close.", "Students should not do gig work."])]),
    (11, 13, "Speech: Our votes, our future",
     "Fellow students, every year we are told that we are the future. I would like to suggest that we are also the present. Decisions taken today about "
     "climate, housing and education will shape our lives for decades, yet in many elections fewer than half of young people bother to vote. Some say that "
     "politicians never listen to us anyway. But politicians listen above all to the people who vote: if we stay at home, our concerns will simply be ignored. "
     "So I am not asking you to support any particular party. I am asking you to register, to inform yourselves and, on election day, to turn up. "
     "Not only will your vote count – it will remind those in power that we are watching.",
     [("What is the speaker’s main aim?", "To persuade young people to vote.", ["To support a particular party.", "To criticise teachers.", "To explain how elections are counted."]),
      ("What does the speaker mean by ‘we are also the present’?", "Today’s decisions already affect young people.", ["Young people are older than they think.", "The future is not important.", "Students should become politicians now."]),
      ("What counter-argument does the speaker mention?", "Politicians never listen to young people anyway.", ["Voting is too expensive.", "Elections are too frequent.", "Young people are too busy."]),
      ("How does the speaker answer this argument?", "Politicians listen above all to people who vote.", ["Politicians always listen to students.", "Young people should stay at home.", "Parties will change their rules."]),
      ("Which stylistic device is used in the last sentence?", "Inversion after ‘Not only’.", ["A rhetorical question.", "A list of numbers.", "A quotation from a politician."])]),
    (11, 13, "Artificial intelligence in hospitals",
     "In a study at a large London hospital, a computer program trained on thousands of X-ray images was able to detect early signs of lung cancer as "
     "accurately as experienced doctors – and in some cases earlier. Supporters believe that such tools could reduce waiting times and allow doctors "
     "to spend more time with patients. Others are more cautious. A program is only as good as the data it has learned from, and if those images come "
     "mainly from one group of people, it may perform worse for others. There is also the question of responsibility: if the computer misses a tumour, "
     "who is to blame? For now, most experts agree that artificial intelligence should support doctors rather than replace them.",
     [("What could the computer program do?", "Detect early signs of lung cancer from X-rays.", ["Perform operations.", "Replace all doctors.", "Train new doctors."]),
      ("What advantage do supporters mention?", "Shorter waiting times and more time for patients.", ["Cheaper hospital food.", "Fewer X-ray machines.", "Higher salaries for doctors."]),
      ("Why might a program perform worse for some people?", "Its training data may come mainly from one group.", ["It is too slow.", "Doctors switch it off.", "It only works in London."]),
      ("Which open question does the text raise?", "Who is responsible if the computer makes a mistake?", ["How much the program costs.", "Whether X-rays are dangerous.", "Why doctors are tired."]),
      ("What do most experts agree on?", "AI should support doctors, not replace them.", ["AI should replace doctors.", "AI is useless in hospitals.", "Doctors should stop using X-rays."])]),
    (11, 13, "Fast fashion",
     "A T-shirt that costs less than a sandwich seems like a bargain, but its real price is often paid elsewhere. The fashion industry is responsible for "
     "a significant share of global carbon emissions, and producing a single pair of jeans can require several thousand litres of water. Many garments "
     "are made in countries where factory workers earn very low wages, and accidents such as the collapse of the Rana Plaza building in Bangladesh in 2013, "
     "in which more than 1,100 people died, have drawn attention to unsafe conditions. In response, second-hand shopping and clothes-swapping events have "
     "become popular among young people. Whether these trends can change an industry built on constant novelty, however, remains to be seen.",
     [("What does the writer mean by ‘its real price is often paid elsewhere’?", "Others pay for the low price, such as workers and the environment.", ["The T-shirt costs more abroad.", "Sandwiches are too expensive.", "Shops add hidden fees."]),
      ("What is said about producing jeans?", "It can require several thousand litres of water.", ["It produces no emissions.", "It is done only by machines.", "It takes several years."]),
      ("Why is the Rana Plaza collapse mentioned?", "It drew attention to unsafe factory conditions.", ["It was the start of fast fashion.", "It made clothes cheaper.", "It closed all factories in Bangladesh."]),
      ("How have many young people responded?", "By buying second-hand and swapping clothes.", ["By buying more new clothes.", "By working in factories.", "By refusing to wear jeans."]),
      ("How does the writer end the text?", "With doubt about whether the trends can change the industry.", ["With a clear solution.", "With an advertisement.", "With praise for fast fashion."])]),
]
