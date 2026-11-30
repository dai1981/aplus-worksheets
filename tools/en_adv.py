# -*- coding: utf-8 -*-
"""
Advanced English grammar for the upper secondary level (Abitur, baccalauréat, about B2).
install(En) adds makers to en_core.En:
  inversion, cleft, mixed_cond, unreal, future_perf, reporting, passive_report, discourse
Every maker takes mode = "fill" (gap), "choose" (which sentence is correct?) or None (both).
Explanation keys (T of the language pack): adv_choose, rv_q, pr_q and the keys in the rows.
"""
import re

BL = "____"

# (sentence with %s, answer, [wrong], key)
INVERSION = [
    ("Never %s such a beautiful sunset.", "have I seen", ["I have seen", "I saw", "saw I"], "inv"),
    ("Rarely %s to the cinema these days.", "do we go", ["we go", "we do go", "go we"], "inv"),
    ("Seldom %s so much rain in July.", "have we had", ["we have had", "we had", "have had we"], "inv"),
    ("Not only %s the exam, but she also got the best mark.", "did she pass", ["she passed", "she did pass", "passed she"], "inv_notonly"),
    ("Not only %s late, but he also forgot his books.", "was he", ["he was", "he is", "did he be"], "inv_notonly"),
    ("No sooner %s home than it started to rain.", "had I got", ["I had got", "I got", "have I got"], "inv_nosooner"),
    ("Hardly %s down when the phone rang.", "had we sat", ["we had sat", "we sat", "have we sat"], "inv_nosooner"),
    ("Scarcely %s the station when the train left.", "had they reached", ["they had reached", "they reached", "have they reached"], "inv_nosooner"),
    ("Only then %s how dangerous the situation was.", "did I realise", ["I realised", "I did realise", "realised I"], "inv_only"),
    ("Only after the meeting %s the truth.", "did they learn", ["they learned", "they did learn", "learned they"], "inv_only"),
    ("Only when you are eighteen %s in a general election.", "can you vote", ["you can vote", "you vote", "vote you"], "inv_only"),
    ("Under no circumstances %s this door.", "should you open", ["you should open", "you open", "open you"], "inv"),
    ("At no time %s in danger.", "were the passengers", ["the passengers were", "the passengers was", "was the passengers"], "inv"),
    ("Little %s that she was about to win the prize.", "did she know", ["she knew", "she did know", "knew she"], "inv"),
    ("Not once %s me during the holidays.", "did he call", ["he called", "he did call", "called he"], "inv"),
    ("Never before %s so many people at a concert.", "had I seen", ["I had seen", "I saw", "saw I"], "inv"),
    ("In no way %s responsible for the accident.", "is the driver", ["the driver is", "the driver was", "does the driver be"], "inv"),
    ("On no account %s your password to anyone.", "should you give", ["you should give", "you give", "give you"], "inv"),
    ("Not until the next morning %s the news.", "did we hear", ["we heard", "we did hear", "heard we"], "inv_only"),
    ("So tired %s that she fell asleep on the bus.", "was she", ["she was", "she is", "did she be"], "inv_so"),
    ("So loud %s that we couldn’t hear each other.", "was the music", ["the music was", "the music is", "did the music be"], "inv_so"),
    ("Nowhere %s such friendly people.", "will you find", ["you will find", "you find", "find you"], "inv"),
    ("%s known about the traffic, I would have left earlier.", "Had I", ["If I", "I had", "Have I"], "inv_cond"),
    ("%s you need any help, please call me.", "Should", ["Would", "Shall", "Had"], "inv_cond"),
    ("%s I you, I would accept the offer.", "Were", ["Was", "If", "Am"], "inv_cond"),
    ("%s the weather been better, we would have gone swimming.", "Had", ["If", "Has", "Was"], "inv_cond"),
    ("%s you have any questions, do not hesitate to contact us.", "Should", ["Would", "Will", "Had"], "inv_cond"),
    ("%s he to resign, the company would be in serious trouble.", "Were", ["Was", "If", "Would"], "inv_cond"),
    ("Not only %s cheaper, it is also faster.", "is the train", ["the train is", "does the train be", "the train"], "inv_notonly"),
    ("Only by working together %s this problem.", "can we solve", ["we can solve", "we solve", "solve we"], "inv_only"),
]

CLEFT = [
    ("It was my sister %s broke the window, not me.", "who", ["which", "what", "whose"], "cleft_it"),
    ("It was in 2019 %s we moved to Leeds.", "that", ["which", "what", "who"], "cleft_it"),
    ("%s I need is a long holiday.", "What", ["That", "Which", "It"], "cleft_what"),
    ("%s she wants is to be left alone.", "What", ["That", "Which", "It"], "cleft_what"),
    ("What annoys me %s the noise from the street.", "is", ["are", "it is", "that"], "cleft_what"),
    ("It is the price %s worries me, not the quality.", "that", ["what", "who", "it"], "cleft_it"),
    ("It wasn’t until midnight %s he came home.", "that", ["which", "what", "who"], "cleft_it"),
    ("What we did %s call the police.", "was", ["were", "it was", "that"], "cleft_what"),
    ("All I want %s a cup of tea.", "is", ["are", "it is", "be"], "cleft_what"),
    ("It’s you %s I want to talk to.", "that", ["what", "which", "whose"], "cleft_it"),
    ("What surprised everyone %s how quickly she learned.", "was", ["were", "it was", "that"], "cleft_what"),
    ("It was only when I got home %s I noticed my phone was missing.", "that", ["which", "what", "who"], "cleft_it"),
    ("What happened %s that the car broke down.", "was", ["were", "it was", "did"], "cleft_what"),
    ("It is not money %s makes people happy.", "that", ["what", "who", "it"], "cleft_it"),
    ("%s was the teacher who noticed the problem.", "It", ["What", "There", "Which"], "cleft_it"),
    ("What I love about Lisbon %s the light.", "is", ["are", "it is", "that"], "cleft_what"),
    ("%s we really need is more time.", "What", ["That", "It", "Which"], "cleft_what"),
    ("It was Shakespeare %s wrote ‘Hamlet’.", "who", ["which", "what", "whom"], "cleft_it"),
    ("It was at the station %s I first met him.", "that", ["which", "what", "who"], "cleft_it"),
    ("What you should do %s talk to your teacher.", "is", ["are", "it is", "that"], "cleft_what"),
    ("It was because of the storm %s the flight was cancelled.", "that", ["why", "what", "which"], "cleft_it"),
    ("All she did %s smile.", "was", ["were", "it was", "that"], "cleft_what"),
    ("What makes this film special %s the music.", "is", ["are", "it is", "that"], "cleft_what"),
    ("It was the noise %s woke me up.", "that", ["what", "who", "it"], "cleft_it"),
    ("%s worries me most is the cost.", "What", ["That", "It", "Which"], "cleft_what"),
    ("It was the coach, not the players, %s made the decision.", "who", ["which", "what", "whose"], "cleft_it"),
]

MIXED = [
    ("If I %s (not / miss) the bus this morning, I would be at work now.", "hadn’t missed", ["didn’t miss", "wouldn’t miss", "haven’t missed"], "mixed_pn"),
    ("If she %s (take) the job in London, she would live there now.", "had taken", ["took", "would take", "has taken"], "mixed_pn"),
    ("If we %s (buy) that house, we would have a garden now.", "had bought", ["bought", "would buy", "have bought"], "mixed_pn"),
    ("If you %s (go) to bed earlier, you wouldn’t be so tired now.", "had gone", ["went", "would go", "have gone"], "mixed_pn"),
    ("If he %s (study) medicine, he would be a doctor today.", "had studied", ["studied", "would study", "has studied"], "mixed_pn"),
    ("If I %s (not / eat) all that cake, I wouldn’t feel sick now.", "hadn’t eaten", ["didn’t eat", "wouldn’t eat", "haven’t eaten"], "mixed_pn"),
    ("If they %s (leave) on time, they would be here by now.", "had left", ["left", "would leave", "have left"], "mixed_pn"),
    ("If I had saved more money, I %s (be) rich now.", "would be", ["would have been", "were", "had been"], "mixed_pn"),
    ("If she had listened to the doctor, she %s (not / be) in hospital now.", "wouldn’t be", ["wouldn’t have been", "isn’t", "hadn’t been"], "mixed_pn"),
    ("If we had booked earlier, we %s (have) a table now.", "would have", ["would have had", "had", "had had"], "mixed_pn"),
    ("If I had learned to drive, I %s (not / need) a lift now.", "wouldn’t need", ["wouldn’t have needed", "didn’t need", "hadn’t needed"], "mixed_pn"),
    ("If you had charged your phone, it %s (work) now.", "would work", ["would have worked", "worked", "had worked"], "mixed_pn"),
    ("If I %s (speak) French, I would have understood the film last night.", "spoke", ["speak", "would speak", "have spoken"], "mixed_np"),
    ("If she %s (not / be) afraid of flying, she would have come to Spain with us.", "weren’t", ["isn’t", "wouldn’t be", "hasn’t been"], "mixed_np"),
    ("If he %s (be) more organised, he wouldn’t have forgotten the meeting.", "were", ["is", "would be", "has been"], "mixed_np"),
    ("If I %s (know) him better, I would have invited him to my party.", "knew", ["know", "would know", "have known"], "mixed_np"),
    ("If I weren’t so busy, I %s (go) to the concert yesterday.", "would have gone", ["would go", "went", "had gone"], "mixed_np"),
    ("If you were a better driver, you %s (not / have) that accident last week.", "wouldn’t have had", ["wouldn’t have", "didn’t have", "hadn’t had"], "mixed_np"),
    ("If she didn’t live so far away, she %s (visit) us last weekend.", "would have visited", ["would visit", "visited", "had visited"], "mixed_np"),
    ("If I were taller, I %s (get) into the basketball team last year.", "would have got", ["would get", "got", "had got"], "mixed_np"),
    ("If we %s (not / have) a dog, we would have gone on holiday abroad.", "didn’t have", ["don’t have", "wouldn’t have", "haven’t had"], "mixed_np"),
    ("If I had won the lottery, I %s (not / work) here now.", "wouldn’t be working", ["wouldn’t have worked", "didn’t work", "hadn’t worked"], "mixed_pn"),
    ("If he hadn’t broken his leg, he %s (play) in the final today.", "would be playing", ["would have played", "played", "had played"], "mixed_pn"),
    ("If I %s (accept) that job, I would be living in Berlin now.", "had accepted", ["accepted", "would accept", "have accepted"], "mixed_pn"),
]

UNREAL = [
    ("It’s time we %s (go) home.", "went", ["go", "will go", "have gone"], "unreal_time"),
    ("It’s high time you %s (find) a job.", "found", ["find", "will find", "have found"], "unreal_time"),
    ("It’s about time they %s (fix) the road.", "fixed", ["fix", "will fix", "have fixed"], "unreal_time"),
    ("It’s time the government %s (do) something about it.", "did", ["does", "will do", "has done"], "unreal_time"),
    ("It’s time I %s (start) revising for my exams.", "started", ["start", "will start", "have started"], "unreal_time"),
    ("It’s high time we %s (have) a serious talk.", "had", ["have", "will have", "have had"], "unreal_time"),
    ("I’d rather you %s (not / tell) anyone.", "didn’t tell", ["don’t tell", "wouldn’t tell", "won’t tell"], "unreal_rather"),
    ("I’d rather you %s (come) tomorrow.", "came", ["will come", "would come", "have come"], "unreal_rather"),
    ("She’d rather we %s (stay) at home tonight.", "stayed", ["will stay", "would stay", "have stayed"], "unreal_rather"),
    ("I’d rather you %s (not / smoke) in here.", "didn’t smoke", ["don’t smoke", "won’t smoke", "wouldn’t smoke"], "unreal_rather"),
    ("I’d rather you %s (pay) in cash.", "paid", ["will pay", "would pay", "have paid"], "unreal_rather"),
    ("I’d rather %s (walk) than take the bus.", "walk", ["walked", "to walk", "walking"], "unreal_rather_self"),
    ("We’d rather %s (not / eat) out tonight.", "not eat", ["didn’t eat", "not to eat", "don’t eat"], "unreal_rather_self"),
    ("She’d rather %s (stay) in a hotel than go camping.", "stay", ["stayed", "to stay", "staying"], "unreal_rather_self"),
    ("You’d better %s (take) an umbrella.", "take", ["to take", "took", "taking"], "unreal_better"),
    ("You’d better %s (not / be) late again.", "not be", ["not to be", "don’t be", "weren’t"], "unreal_better"),
    ("We’d better %s (leave) now or we’ll miss the train.", "leave", ["to leave", "left", "leaving"], "unreal_better"),
    ("You’d better %s (call) your mother.", "call", ["to call", "called", "calling"], "unreal_better"),
    ("He talks as if he %s (know) everything.", "knew", ["would know", "has known", "know"], "unreal_asif"),
    ("She looked as if she %s (see) a ghost.", "had seen", ["has seen", "would see", "sees"], "unreal_asif"),
    ("He acts as though he %s (be) the boss.", "were", ["would be", "has been", "be"], "unreal_asif"),
    ("Suppose you %s (lose) your passport – what would you do?", "lost", ["will lose", "would lose", "have lost"], "unreal_suppose"),
    ("Imagine you %s (can) live anywhere – where would you go?", "could", ["can", "will can", "would can"], "unreal_suppose"),
]

FUTURE = [
    ("By next June I %s (finish) school.", "will have finished", ["will be finishing", "have finished", "had finished"], "fperf"),
    ("By the time you arrive, we %s (eat) dinner.", "will have eaten", ["had eaten", "ate", "are eating"], "fperf"),
    ("This time tomorrow I %s (lie) on a beach.", "will be lying", ["will have lain", "lie", "lay"], "fprog"),
    ("Don’t call at eight – we %s (watch) the match.", "will be watching", ["will have watched", "watch", "watched"], "fprog"),
    ("By 2030 scientists %s (find) a cure.", "will have found", ["will be finding", "have found", "found"], "fperf"),
    ("In ten years’ time she %s (work) here for twenty years.", "will have worked", ["has worked", "works", "worked"], "fperf"),
    ("At 9 a.m. tomorrow they %s (fly) to Rome.", "will be flying", ["will have flown", "fly", "flew"], "fprog"),
    ("By the end of the month I %s (read) all the books on the list.", "will have read", ["will be reading", "have read", "had read"], "fperf"),
    ("I %s (see) Tom at the meeting, so I can give him your message.", "will be seeing", ["will have seen", "see", "saw"], "fprog"),
    ("By the time the film starts, we %s (buy) the popcorn.", "will have bought", ["buy", "had bought", "are buying"], "fperf"),
    ("Next week at this time we %s (sit) our exams.", "will be sitting", ["will have sat", "sit", "sat"], "fprog"),
    ("By Friday he %s (paint) the whole house.", "will have painted", ["paints", "painted", "had painted"], "fperf"),
    ("When you get home, I %s (cook) dinner, so come into the kitchen.", "will be cooking", ["cook", "cooked", "have cooked"], "fprog"),
    ("By the time she retires, she %s (teach) for forty years.", "will have taught", ["teaches", "taught", "has taught"], "fperf"),
    ("The train %s (leave) by the time we get to the station.", "will have left", ["leaves", "left", "had left"], "fperf"),
    ("In 2040 many people %s (drive) electric cars.", "will be driving", ["drive", "drove", "have driven"], "fprog"),
    ("By midnight the party %s (end).", "will have ended", ["ends", "ended", "had ended"], "fperf"),
    ("By the time you read this letter, I %s (leave) the country.", "will have left", ["leave", "left", "am leaving"], "fperf"),
    ("This time next year I %s (study) at university.", "will be studying", ["will have studied", "study", "studied"], "fprog"),
    ("She %s (not / finish) the report by Monday – it’s far too long.", "won’t have finished", ["doesn’t finish", "didn’t finish", "hadn’t finished"], "fperf"),
    ("At midnight we %s (celebrate) the new year.", "will be celebrating", ["will have celebrated", "celebrate", "celebrated"], "fprog"),
    ("By next summer they %s (build) the new bridge.", "will have built", ["build", "built", "had built"], "fperf"),
    ("I can’t meet you at six – I %s (work) then.", "will be working", ["will have worked", "work", "worked"], "fprog"),
    ("By the age of 30, I hope I %s (travel) round the world.", "will have travelled", ["travel", "travelled", "had travelled"], "fperf"),
]

# (direct speech, report with %s, answer, [wrong], key)
REPORTING = [
    ("‘I didn’t take the money,’ said Tom.", "Tom denied %s the money.", "taking", ["to take", "take", "took"], "rv_ing"),
    ("‘I broke the vase,’ Lisa said.", "Lisa admitted %s the vase.", "breaking", ["to break", "break", "broke"], "rv_ing"),
    ("‘Let’s go to the cinema,’ said Sam.", "Sam suggested %s to the cinema.", "going", ["to go", "us to go", "go"], "rv_ing"),
    ("‘Why don’t you join a club?’ my friend said.", "My friend suggested %s a club.", "joining", ["to join", "me to join", "join"], "rv_ing"),
    ("‘It was me who left the door open,’ said Max.", "Max admitted %s the door open.", "leaving", ["to leave", "leave", "left"], "rv_ing"),
    ("‘I’ll help you,’ said Anna.", "Anna offered %s me.", "to help", ["helping", "help", "me to help"], "rv_to"),
    ("‘I won’t lend you my car,’ said Dad.", "Dad refused %s me his car.", "to lend", ["lending", "lend", "me to lend"], "rv_to"),
    ("‘I’ll be on time,’ Ben said.", "Ben promised %s on time.", "to be", ["being", "be", "me to be"], "rv_to"),
    ("‘Yes, I’ll come to the party,’ said Joe.", "Joe agreed %s to the party.", "to come", ["coming", "come", "me to come"], "rv_to"),
    ("‘I’ll call the police if you don’t leave,’ he said.", "He threatened %s the police.", "to call", ["calling", "call", "us to call"], "rv_to"),
    ("‘Don’t touch the wire!’ the man said to us.", "The man warned us not %s the wire.", "to touch", ["touching", "touch", "touched"], "rv_obj"),
    ("‘You should see a doctor,’ she told him.", "She advised him %s a doctor.", "to see", ["seeing", "see", "saw"], "rv_obj"),
    ("‘Please call me later,’ he said to me.", "He asked me %s him later.", "to call", ["calling", "call", "called"], "rv_obj"),
    ("‘Finish the work today!’ the boss told them.", "The boss ordered them %s the work that day.", "to finish", ["finishing", "finish", "finished"], "rv_obj"),
    ("‘Remember to lock the door,’ she said to me.", "She reminded me %s the door.", "to lock", ["locking", "lock", "locked"], "rv_obj"),
    ("‘Don’t forget your passport,’ Mum said to me.", "Mum reminded me not %s my passport.", "to forget", ["forgetting", "forget", "forgot"], "rv_obj"),
    ("‘Please, please let me go to the concert!’ she said to her parents.", "She begged her parents %s her go.", "to let", ["letting", "let", "that let"], "rv_obj"),
    ("‘You can use my laptop,’ he said to me.", "He allowed me %s his laptop.", "to use", ["using", "use", "used"], "rv_obj"),
    ("‘I think you should apply,’ my teacher said to me.", "My teacher encouraged me %s.", "to apply", ["applying", "apply", "applied"], "rv_obj"),
    ("‘I’m sorry I was late,’ said Kate.", "Kate apologised for %s late.", "being", ["to be", "be", "she was"], "rv_prep"),
    ("‘You stole my bike!’ he said to her.", "He accused her of %s his bike.", "stealing", ["to steal", "steal", "stole"], "rv_prep"),
    ("‘Well done for winning the race!’ she said to me.", "She congratulated me on %s the race.", "winning", ["to win", "win", "won"], "rv_prep"),
    ("‘I’ll pay – I insist!’ said Mia.", "Mia insisted on %s the bill.", "paying", ["to pay", "pay", "paid"], "rv_prep"),
    ("‘I’m going to be a pilot one day,’ said Leo.", "Leo dreamed of %s a pilot one day.", "becoming", ["to become", "become", "became"], "rv_prep"),
    ("‘The hotel was dirty and noisy,’ Mr Smith said.", "Mr Smith complained that the hotel %s dirty and noisy.", "had been", ["is been", "has being", "be"], "rv_that"),
    ("‘I have never cheated in a test,’ said Ella.", "Ella claimed that she %s in a test.", "had never cheated", ["never cheats", "never cheat", "never cheating"], "rv_that"),
]

# (active sentence, passive frame with %s, answer, [wrong], key)
PASSIVE_REPORT = [
    ("People say that he is very rich.", "He is said %s very rich.", "to be", ["being", "be", "that he is"], "pr_inf"),
    ("People believe that the painting is worth millions.", "The painting is believed %s worth millions.", "to be", ["being", "be", "is"], "pr_inf"),
    ("Experts expect that the storm will hit the coast tonight.", "The storm is expected %s the coast tonight.", "to hit", ["hitting", "hit", "will hit"], "pr_inf"),
    ("People say that she lived in Paris as a child.", "She is said %s in Paris as a child.", "to have lived", ["to live", "living", "lived"], "pr_perf"),
    ("The police think that the thief escaped through the window.", "The thief is thought %s through the window.", "to have escaped", ["to escape", "escaping", "escaped"], "pr_perf"),
    ("People believe that the castle was built in 1200.", "The castle is believed %s in 1200.", "to have been built", ["to be built", "to have built", "being built"], "pr_perf"),
    ("It is reported that the minister is ill.", "The minister is reported %s ill.", "to be", ["being", "be", "is"], "pr_inf"),
    ("People say that the company is losing money.", "The company is said %s money.", "to be losing", ["to lose", "losing", "to have losing"], "pr_prog"),
    ("People know that he is a good singer.", "It %s that he is a good singer.", "is known", ["knows", "is knowing", "has known"], "pr_it"),
    ("People think that the economy will grow.", "It %s that the economy will grow.", "is thought", ["thinks", "has thought", "is thinking"], "pr_it"),
    ("People expect that prices will rise.", "Prices are expected %s.", "to rise", ["rising", "rise", "that rise"], "pr_inf"),
    ("People believe that the ship sank in a storm.", "The ship is believed %s in a storm.", "to have sunk", ["to sink", "sinking", "sank"], "pr_perf"),
    ("They say that the restaurant is excellent.", "It %s that the restaurant is excellent.", "is said", ["says", "is saying", "has said"], "pr_it"),
    ("People claim that the singer has cancelled the tour.", "The singer is claimed %s the tour.", "to have cancelled", ["to cancel", "cancelling", "cancelled"], "pr_perf"),
    ("Reports say that the two leaders are meeting today.", "The two leaders are reported %s today.", "to be meeting", ["to meet", "meeting", "to have meeting"], "pr_prog"),
    ("People consider him the best player in the league.", "He is considered %s the best player in the league.", "to be", ["being", "be", "is"], "pr_inf"),
    ("People suppose that the house is haunted.", "The house is supposed %s haunted.", "to be", ["being", "be", "is"], "pr_inf"),
    ("It is thought that the fire started in the kitchen.", "The fire is thought %s in the kitchen.", "to have started", ["to start", "starting", "started"], "pr_perf"),
    ("People estimate that the project will cost £2 million.", "The project is estimated %s £2 million.", "to cost", ["costing", "cost", "to have cost"], "pr_inf"),
    ("People say that the actor is writing a book.", "The actor is said %s a book.", "to be writing", ["to write", "writing", "to have writing"], "pr_prog"),
    ("People believe that the tickets have sold out.", "The tickets are believed %s out.", "to have sold", ["to sell", "selling", "sold"], "pr_perf"),
    ("Scientists know that the climate is changing.", "It %s that the climate is changing.", "is known", ["knows", "is knowing", "has known"], "pr_it"),
    ("People thought that he was a spy.", "He was thought %s a spy.", "to be", ["being", "be", "as"], "pr_inf"),
    ("People believe that the President is staying in a hotel.", "It %s that the President is staying in a hotel.", "is believed", ["believes", "is believing", "has believed"], "pr_it"),
]

DISCOURSE = [
    ("Online shopping is convenient. %s, it can hurt local shops.", "However", ["Therefore", "Moreover", "For instance"], "dc_contrast"),
    ("Cars pollute the air. %s, they cause a lot of noise.", "Furthermore", ["However", "Nevertheless", "Consequently"], "dc_add"),
    ("The factory closed. %s, hundreds of people lost their jobs.", "As a result", ["However", "In addition", "On the other hand"], "dc_result"),
    ("%s it was raining, the match went ahead.", "Although", ["Because", "Despite", "However"], "dc_concession"),
    ("%s the rain, the match went ahead.", "Despite", ["Although", "Because", "However"], "dc_concession"),
    ("Many people now work from home %s they want to avoid long journeys.", "because", ["although", "despite", "whereas"], "dc_cause"),
    ("Some cities have banned cars. Oslo, %s, has made its centre almost car-free.", "for example", ["however", "therefore", "in contrast"], "dc_example"),
    ("%s, social media has both advantages and disadvantages.", "In conclusion", ["For example", "Moreover", "Despite"], "dc_conclusion"),
    ("Some people love city life, %s others prefer the countryside.", "whereas", ["because", "so that", "despite"], "dc_contrast"),
    ("He trained every day %s he could win the race.", "so that", ["although", "whereas", "unless"], "dc_purpose"),
    ("You won’t pass the exam %s you study harder.", "unless", ["if", "although", "because"], "dc_condition"),
    ("The plan is expensive. %s, it is the best option we have.", "Nevertheless", ["Therefore", "Moreover", "For example"], "dc_concession"),
    ("Tourism brings money to the region. %s, it can damage the environment.", "On the other hand", ["As a result", "Furthermore", "For instance"], "dc_contrast"),
    ("The tickets were sold out. %s, we watched the concert online.", "Therefore", ["Moreover", "Although", "For example"], "dc_result"),
    ("%s his hard work, he failed the exam.", "In spite of", ["Although", "Because", "However"], "dc_concession"),
    ("%s the high cost, many families cannot afford a car.", "Due to", ["Despite", "Although", "However"], "dc_cause"),
    ("Firstly, uniforms are cheap. %s, they make everyone look equal.", "Secondly", ["However", "Therefore", "In conclusion"], "dc_add"),
    ("I’ll come to the party %s I finish my homework in time.", "provided that", ["unless", "although", "whereas"], "dc_condition"),
    ("The museum is free. %s, it is open every day of the week.", "In addition", ["However", "Therefore", "Despite"], "dc_add"),
    ("Fast food is cheap. %s, it is often unhealthy.", "However", ["Therefore", "In addition", "For example"], "dc_contrast"),
    ("Electric cars are quiet. %s, they produce no exhaust fumes.", "Moreover", ["Nevertheless", "Consequently", "Despite"], "dc_add"),
    ("Prices went up, %s fewer people bought tickets.", "so", ["although", "because", "whereas"], "dc_result"),
    ("The bridge was closed %s the storm.", "because of", ["because", "although", "despite"], "dc_cause"),
    ("Some students prefer exams. Others, %s, find coursework fairer.", "on the other hand", ["therefore", "for example", "as a result"], "dc_contrast"),
    ("She is very talented. %s, she is extremely hard-working.", "What is more", ["However", "Even though", "As a result"], "dc_add"),
    ("%s the government acts quickly, the problem will get worse.", "Unless", ["If", "Although", "Because"], "dc_condition"),
    ("Recycling is important %s it reduces waste.", "since", ["although", "unless", "whereas"], "dc_cause"),
    ("The film was long; %s, it was never boring.", "nevertheless", ["therefore", "moreover", "consequently"], "dc_concession"),
    ("Many species are in danger, %s the tiger and the orangutan.", "such as", ["for instance of", "as a result", "whereas"], "dc_example"),
    ("%s, the advantages of the new law outweigh the disadvantages.", "All things considered", ["For instance", "In addition", "Whereas"], "dc_conclusion"),
    ("She saved money every month %s buy a car.", "in order to", ["so that", "because of", "despite"], "dc_purpose"),
    ("%s it is cheaper, many people still prefer to fly rather than take the train.", "Even though", ["Because", "Despite", "So that"], "dc_concession"),
]


def _strip(s):
    return re.sub(r" \([^)]*\)", "", s)


def _cap(s):
    return s[0].upper() + s[1:] if s else s


def install(En):
    from en_core import item

    def _rows(self, rows, mode, qkey=None, rep=None):
        R = self.R

        def f():
            m = mode or R.choice(["fill", "choose"])
            if rep:
                orig, frame, a, wr, k = R.choice(rows)
                good = frame % a
                if m == "fill":
                    q = self.t(qkey, d=orig) + "<br>" + frame % BL
                    return self.mk(q, a, wr, self.t(k, s=good))
                q = self.t(qkey, d=orig) + "<br>" + self.t("adv_choose")
                return self.mk(q, good, [frame % w for w in wr], self.t(k, s=good))
            fr, a, wr, k = R.choice(rows)
            good = _cap(_strip(fr % a))
            if m == "fill":
                return self.mk(self.t("fill") + " " + fr % BL, a, wr, self.t(k, s=good))
            bad = [_cap(_strip(fr % w)) for w in wr]
            return self.mk(self.t("adv_choose"), good, bad, self.t(k, s=good))
        return f

    En._rows = _rows
    En.inversion = lambda self, mode=None: self._rows(INVERSION, mode)
    En.cleft = lambda self, mode=None: self._rows(CLEFT, mode)
    En.mixed_cond = lambda self, mode=None: self._rows(MIXED, mode)
    En.unreal = lambda self, mode=None: self._rows(UNREAL, mode)
    En.future_perf = lambda self, mode=None: self._rows(FUTURE, mode)
    En.reporting = lambda self, mode=None: self._rows(REPORTING, mode, "rv_q", True)
    En.passive_report = lambda self, mode=None: self._rows(PASSIVE_REPORT, mode, "pr_q", True)
    En.discourse = lambda self, mode=None: self._rows(DISCOURSE, mode)
