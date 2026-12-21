# -*- coding: utf-8 -*-
"""Life in the UK test practice, part 3: government and law (drv.py uk-life government-and-law)."""
import drv
import uk_life_c as C


def U(*a, **k):
    return drv.U("uk-life", *a, **k)


# ================================================================ 1. the monarchy and Parliament
ROLE = [
    ("the Prime Minister", "leads the government and appoints the members of the Cabinet", "r"),
    ("the Chancellor of the Exchequer", "is responsible for the economy", "r"),
    ("the Home Secretary", "is responsible for crime, policing and immigration", "r"),
    ("the Foreign Secretary", "manages the UK’s relationship with foreign countries", "r"),
    ("the Speaker", "keeps order in the House of Commons during debates", "r"),
    ("the Leader of the Opposition", "leads the second-largest party in the House of Commons", "r"),
    ("the monarch", "is the head of state of the UK", "r"),
    ("a whip", "makes sure that MPs of their party attend and vote", "r"),
    ("a civil servant", "carries out government policy and is politically neutral", "r"),
    ("an MP", "represents a constituency in the House of Commons", "r"),
    ("a life peer", "is appointed to the House of Lords for life", "r"),
    ("the shadow cabinet", "is made up of senior members of the main opposition party", "r"),
]
PARL_GROUPS = {
    "something the monarch does": ["opens each new session of Parliament", "gives Royal Assent to new laws", "appoints the Prime Minister",
                                   "meets the Prime Minister regularly", "represents the UK at home and abroad"],
    "something the House of Lords does": ["checks laws passed by the House of Commons", "suggests amendments to laws", "includes life peers and bishops",
                                          "has members who are not elected"],
    "something the House of Commons does": ["has 650 elected MPs", "debates and makes new laws", "holds Prime Minister’s Questions every week",
                                            "is chaired by the Speaker"],
}
WHERE = [("10 Downing Street", "the official home of the Prime Minister"), ("Chequers", "the Prime Minister’s country house"),
         ("The Palace of Westminster", "the building where the UK Parliament meets"), ("Hansard", "the official record of debates in Parliament")]
PARL_QA = [
    ("What kind of government does the UK have?", "A parliamentary democracy with a constitutional monarch", ["An absolute monarchy", "A presidential republic", "A military government"],
     "The monarch is head of state, but the elected government and Parliament make the decisions."),
    ("Is the UK constitution written down in one document?", "No, it is made up of laws, conventions and court judgements", ["Yes, in one document written in 1215",
     "Yes, in the Bill of Rights only", "Yes, in a document written in 1707"], "It is often called an ‘unwritten’ constitution."),
    ("Who is the head of state of the UK?", "King Charles III", ["The Prime Minister", "The Speaker", "The Archbishop of Canterbury"],
     "The monarch is also head of state of many other Commonwealth countries, such as Canada, Australia and New Zealand."),
    ("Who is the heir to the throne?", "Prince William, the Prince of Wales", ["Prince Harry", "Princess Anne", "Prince Edward"],
     "The King’s eldest son, William, is the heir."),
    ("What does the monarch do at the start of each new session of Parliament?", "Gives a speech that sets out the government’s plans", ["Chooses the new MPs",
     "Writes all the new laws", "Elects the Speaker"], "It is called the King’s Speech."),
    ("How many MPs are there in the House of Commons?", "650", ["600", "450", "750"], "Each MP represents one constituency."),
    ("Who chooses the members of the House of Lords?", "They are not elected; most are appointed life peers", ["They are elected by the public", "They are chosen by MPs",
     "They are chosen by local councils"], "The House of Lords also includes some hereditary peers and senior bishops of the Church of England."),
    ("What can the House of Commons do if the House of Lords disagrees with a law?", "Overrule the House of Lords in some cases", ["Nothing; the Lords always decide",
     "Ask the monarch to dissolve the Lords", "Hold a new general election at once"], "The House of Commons is the more important of the two Houses."),
    ("How is the Speaker chosen?", "By other MPs in a secret ballot", ["By the monarch", "By the Prime Minister", "By a public vote"],
     "The Speaker is politically neutral and makes sure the rules are followed."),
    ("Who becomes Prime Minister?", "The leader of the party that can command a majority in the House of Commons", ["The oldest MP",
     "Whoever the monarch prefers", "The winner of a national vote for Prime Minister"], "The Prime Minister appoints the Cabinet ministers."),
    ("What is the Cabinet?", "A group of about 20 senior MPs who make important decisions about government policy", ["The monarch’s family", "All members of the House of Lords",
     "The judges of the Supreme Court"], "Many Cabinet decisions must be voted on by Parliament."),
    ("What happens every week while Parliament is sitting?", "Prime Minister’s Questions", ["A general election", "The King’s Speech", "A referendum"],
     "The Leader of the Opposition and other MPs ask the Prime Minister questions."),
    ("What is the job of the opposition?", "To challenge the government and offer other policies", ["To help the monarch", "To choose the judges", "To run the civil service"],
     "The second-largest party in the House of Commons is the official opposition."),
    ("What are civil servants expected to be?", "Politically neutral", ["Members of the governing party", "Elected by the public", "Members of the House of Lords"],
     "They do not change when the government changes."),
    ("What must happen for a bill to become an Act of Parliament?", "It must be passed by both Houses and receive Royal Assent", ["It must be signed by the Prime Minister only",
     "It must win a referendum", "It must be approved by the Supreme Court"], "Royal Assent is given by the monarch."),
    ("What is Hansard?", "The official record of what is said in Parliament", ["A list of all MPs’ salaries", "A guide to the Royal Family", "A law about elections"],
     "It is published so that anyone can read the debates."),
    ("Can members of the public watch debates in Parliament?", "Yes, from the public galleries, free of charge", ["No, debates are secret", "Only British citizens with a ticket",
     "Only on the King’s birthday"], "Debates are also broadcast on television and online."),
    ("What is the national anthem sung at important events?", "God Save the King", ["Jerusalem", "Land of Hope and Glory", "Rule, Britannia!"], "It asks God to protect the monarch."),
]
PARL_TF = [
    "there are [650|450|750|129] MPs in the House of Commons",
    "the Prime Minister’s official home is [10 Downing Street|Buckingham Palace|Chequers|Westminster Abbey]",
    "the Prime Minister’s country house is called [Chequers|Windsor|Balmoral|Holyrood]",
    "the minister responsible for the economy is the [Chancellor of the Exchequer|Home Secretary|Foreign Secretary|Speaker]",
    "the minister responsible for crime, policing and immigration is the [Home Secretary|Foreign Secretary|Chancellor of the Exchequer|Prime Minister]",
    "the Speaker is chosen by [MPs in a secret ballot|the monarch|the Prime Minister|the public]",
    "members of the House of Lords are [not elected by the public|elected every five years|chosen by local councils|elected by MPs]",
    "the House of Lords includes senior bishops of the [Church of England|Church of Scotland|Roman Catholic Church|Methodist Church]",
    "the monarch’s speech at the opening of Parliament is called the [King’s Speech|Prime Minister’s Questions|Budget|Royal Assent]",
    "the heir to the throne is [Prince William|Prince Harry|Princess Anne|Prince Edward]",
    "the King’s role in government is mostly [ceremonial|to write new laws|to lead the army in battle|to choose the MPs]",
    "civil servants are expected to be politically [neutral|loyal to the governing party|elected|appointed by the opposition]",
    "the second-largest party in the House of Commons is called the [opposition|Cabinet|civil service|Commonwealth]",
    "Prime Minister’s Questions takes place [every week while Parliament is sitting|once a year|every month|only after an election]",
    "the official record of proceedings in Parliament is called [Hansard|the Domesday Book|Magna Carta|the Bill of Rights]",
    "a new law needs the [Royal Assent|Prime Minister’s signature only|Speaker’s vote|Supreme Court’s approval] before it becomes an Act",
    "the UK has a [constitutional monarchy|absolute monarchy|presidential system|military government]",
    ("The UK constitution is not written in a single document.", "The UK constitution is written in one document called the Bill of Rights."),
    ("Life peers are appointed by the monarch on the advice of the Prime Minister.", "Life peers are elected by voters in their local area."),
]

# ================================================================ 2. elections and devolution
DEVO = [("the Scottish Parliament", "Edinburgh (Holyrood)"), ("the Senedd (Welsh Parliament)", "Cardiff Bay"), ("the Northern Ireland Assembly", "Stormont, Belfast"),
        ("the UK Parliament", "Westminster, London")]
PARTY = [("the Scottish National Party (SNP)", "Scotland"), ("Plaid Cymru", "Wales"), ("the Democratic Unionist Party (DUP)", "Northern Ireland"),
         ("Sinn Féin", "Northern Ireland")]
VOTE_GROUPS = {
    "someone who can vote in a UK general election": ["a British citizen aged 18 living in the UK", "an Irish citizen aged 25 living in the UK",
                                                       "a qualifying Commonwealth citizen aged 30 living in the UK"],
    "a way to vote": ["in person at a polling station", "by post", "by proxy, when someone votes for you"],
    "a way to contact your MP": ["writing a letter", "going to their surgery", "phoning their office", "sending an email"],
}
ELEC_QA = [
    ("How often must there be a general election for the UK Parliament?", "At least every five years", ["Every year", "Every ten years", "Every two years"],
     "An election can be called earlier."),
    ("How are MPs elected?", "By the ‘first past the post’ system: the candidate with the most votes wins", ["By proportional representation", "By MPs voting for each other",
     "By the monarch choosing them"], "The party with the most MPs usually forms the government."),
    ("What is a by-election?", "An election held when an MP dies or resigns", ["An election for local councils", "An election for the House of Lords",
     "A second vote after a tie"], "Only the voters in that constituency take part."),
    ("What must you do before you can vote?", "Register on the electoral register", ["Pass the Life in the UK test again", "Pay a voting fee", "Join a political party"],
     "You can register online. In Northern Ireland a different system called individual registration applies to everyone."),
    ("Who can vote in UK general elections?", "UK citizens, qualifying Commonwealth citizens and Irish citizens living in the UK, aged 18 or over",
     ["Everyone living in the UK of any nationality", "Only people born in the UK", "Only people who own a house"], "Members of the House of Lords cannot vote in general elections."),
    ("Why is voting in the UK done in secret?", "So that no one can put pressure on you about how to vote", ["Because voting is illegal", "So that the result is unknown for a year",
     "So that MPs can choose who wins"], "Nobody else can see your ballot paper unless you show them."),
    ("When are polling stations usually open on election day?", "From 7 am to 10 pm", ["From 9 am to 5 pm", "All day and all night", "From noon to midnight"],
     "Election day is usually a Thursday."),
    ("What do voters in Great Britain need to show at a polling station for a UK general election?", "Photo identification", ["A passport only", "A letter from their MP",
     "Proof of income"], "Photo ID is required at polling stations in Great Britain from 2023, and has long been required in Northern Ireland."),
    ("What is devolution?", "Giving some powers from the UK government to Scotland, Wales and Northern Ireland", ["The UK leaving the EU", "Making the monarch more powerful",
     "Ending local councils"], "Policy on defence, foreign affairs, immigration and taxation (apart from some powers) stays with the UK government."),
    ("Where does the Scottish Parliament meet?", "In Holyrood, Edinburgh", ["In Glasgow", "At Stormont", "In Westminster"], "It was first elected in 1999."),
    ("Where does the Senedd (the Welsh Parliament) meet?", "In Cardiff Bay", ["In Swansea", "In Westminster", "In Bangor"], "It was called the National Assembly for Wales until 2020."),
    ("Where does the Northern Ireland Assembly meet?", "At Stormont in Belfast", ["In Dublin", "In Derry", "In Westminster"], "Power is shared between the main parties."),
    ("Which voting system is used to elect the Scottish Parliament?", "A form of proportional representation", ["First past the post only", "The monarch chooses the members",
     "MPs choose the members"], "Proportional representation gives parties seats in line with their share of the vote."),
    ("At what age can people vote in Scottish Parliament and Senedd elections?", "16", ["18", "21", "14"], "People aged 16 and 17 can also vote in local elections in Scotland and Wales."),
    ("What do local councils do?", "Provide services such as education, refuse collection, libraries and planning", ["Make laws about defence", "Run the army",
     "Appoint the Prime Minister"], "They are paid for by council tax and by money from central government."),
    ("When are most local elections held?", "In May", ["In December", "In January", "In August"], "Councillors are elected for their area."),
    ("Who leads the government of the Scottish Parliament?", "The First Minister", ["The Prime Minister", "The Speaker", "The Secretary of State for Scotland"],
     "Wales and Northern Ireland also have a First Minister."),
    ("What is a pressure group?", "An organisation that tries to influence government policy", ["A political party that stands for election", "A group of judges",
     "A type of local council"], "Pressure groups play an important role in politics."),
    ("Who can stand for election as an MP?", "Most citizens of the UK, Ireland or a Commonwealth country aged 18 or over", ["Only people born in London",
     "Only members of the House of Lords", "Only people over 40"], "Some people, such as members of the armed forces, civil servants and people found guilty of certain crimes, cannot stand."),
]
ELEC_TF = [
    "a general election for the UK Parliament must be held at least every [five years|year|ten years|seven years]",
    "the voting age for UK general elections was lowered from 21 to 18 in [1969|1928|1999|1918]",
    "the Scottish Parliament has [129|650|60|90] members",
    "the Scottish Parliament is in [Edinburgh|Glasgow|Stirling|Aberdeen]",
    "the Senedd is in [Cardiff Bay|Swansea|Bangor|Westminster]",
    "the Northern Ireland Assembly meets at [Stormont|Holyrood|Westminster|Cardiff Bay]",
    "the Scottish Parliament and the Welsh Assembly were first elected in [1999|1979|2014|1707]",
    "the Northern Ireland Assembly was set up after the [Good Friday Agreement|Act of Union|Reform Act|Magna Carta]",
    "MPs are elected by the [first past the post|proportional representation|lottery|appointment] system",
    "an election held when an MP dies or resigns is called a [by-election|general election|referendum|local election]",
    "polling stations are usually open from [7 am to 10 pm|9 am to 5 pm|8 am to 6 pm|noon to midnight]",
    "the record of everyone who can vote is called the [electoral register|census|Hansard|Domesday Book]",
    "members of the [House of Lords|House of Commons|Scottish Parliament|armed forces] cannot vote in general elections",
    "in Scotland and Wales, people can vote in local and devolved elections from the age of [16|18|21|14]",
    "local elections for councillors are usually held in [May|December|August|January]",
    "the leader of the Welsh Government is called the [First Minister|Prime Minister|Speaker|Mayor of Wales]",
    "Plaid Cymru is a political party in [Wales|Scotland|Northern Ireland|London]",
    "the Scottish National Party (SNP) is a political party based in [Scotland|Wales|Northern Ireland|Cornwall]",
    "Sinn Féin and the DUP are political parties in [Northern Ireland|Scotland|Wales|London]",
    "London has an elected Mayor and the [London Assembly|London Senate|City Council of Westminster|Greater Parliament]",
    ("You can contact your MP by letter, phone or email, or by visiting their local surgery.", "Only party members are allowed to contact their MP."),
    ("Voting is done in secret, and no one may force you to vote for a particular candidate.", "Your employer has the right to know how you voted."),
]

# ================================================================ 3. the law, courts and police
COURT = [("A magistrates’ court", "deals with most minor criminal cases in England, Wales and Northern Ireland"),
         ("The Crown Court", "deals with serious criminal cases in England, Wales and Northern Ireland, with a judge and a jury"),
         ("A youth court", "hears cases for young people aged 10 to 17 in England, Wales and Northern Ireland"),
         ("The county court", "deals with civil disputes in England and Wales, such as debts and personal injury"),
         ("A Justice of the Peace Court", "deals with minor criminal cases in Scotland"),
         ("The Sheriff Court", "deals with most criminal and civil cases in Scotland"),
         ("The High Court of Justiciary", "deals with the most serious criminal cases in Scotland"),
         ("The Supreme Court", "is the final court of appeal in the UK for civil cases"),
         ("The Children’s Hearings System", "deals with children and young people who commit offences in Scotland")]
LAW_GROUPS = {
    "a criminal offence": ["carrying a weapon", "selling tobacco to someone under 18", "buying alcohol for someone under 18", "forcing someone to marry",
                          "female genital mutilation", "drink-driving", "domestic violence", "racial harassment"],
    "a matter for the civil courts": ["a dispute with a landlord about repairs", "a dispute about faulty goods you bought", "an unpaid debt", "unfair dismissal from work"],
    "a duty of the police": ["protecting life and property", "preventing disturbances", "preventing and detecting crime"],
}
COMPLAIN = [("England and Wales", "the Independent Office for Police Conduct"), ("Scotland", "the Police Investigations and Review Commissioner"),
            ("Northern Ireland", "the Police Ombudsman")]
LAW_QA = [
    ("What does ‘the rule of law’ mean?", "Everyone, including the government, must obey the law", ["Only the police must obey the law", "The monarch makes all the laws",
     "Laws apply only to adults"], "Judges are independent of the government."),
    ("What are the main duties of the police?", "To protect life and property, prevent disturbances, and prevent and detect crime", ["To make new laws", "To choose judges",
     "To collect taxes"], "The police must also obey the law."),
    ("What are Police Community Support Officers (PCSOs)?", "Uniformed staff who support the police, patrol and help the public", ["Judges in small courts",
     "Volunteers who decide on crimes", "Private security guards"], "They have some powers, but not all the powers of police officers."),
    ("Who are Police and Crime Commissioners?", "People elected in England and Wales to make sure the police are effective", ["Senior judges", "Members of the House of Lords",
     "Officers chosen by the Home Secretary"], "They set local police priorities and budgets."),
    ("What number should you call in an emergency?", "999 or 112", ["101", "111", "100"], "Use 101 for non-emergency calls to the police."),
    ("Who usually hears cases in a magistrates’ court?", "Magistrates, who are usually unpaid volunteers without legal qualifications", ["A judge and a jury of 12",
     "Members of Parliament", "Police officers"], "In Northern Ireland, cases in magistrates’ courts are heard by a District Judge."),
    ("How many people are on a jury in England, Wales and Northern Ireland?", "12", ["15", "10", "6"], "In Scotland a criminal jury has 15 members."),
    ("How many people are on a criminal jury in Scotland?", "15", ["12", "10", "21"], "In England, Wales and Northern Ireland a jury has 12 members."),
    ("How are people chosen for jury service?", "At random from the electoral register", ["By the judge", "By volunteering online", "By the police"],
     "If you are called you must do it, unless you have a good reason."),
    ("What is the small claims procedure in England and Wales?", "An informal way to settle disputes involving up to £10,000", ["A court for serious crimes", "A way to vote by post",
     "A tax for small businesses"], "It avoids the cost of a full court case; you do not need a lawyer."),
    ("Who can give you free advice on legal problems?", "Citizens Advice", ["The House of Lords", "Your MP’s whip", "The Bank of England"],
     "Solicitors also give advice, but they charge; you may get legal aid to help with the cost."),
    ("What did the Human Rights Act 1998 do?", "It made the European Convention on Human Rights part of UK law", ["It set up the NHS", "It gave women the vote", "It ended the monarchy"],
     "The Convention was drawn up by the Council of Europe, which is separate from the EU."),
    ("Is forced marriage a crime in the UK?", "Yes, it is a criminal offence", ["No, it is allowed with a parent’s agreement", "Only in England", "Only if the person is under 16"],
     "A forced marriage is one where one or both people do not agree. Courts can also make Forced Marriage Protection Orders."),
    ("Is domestic violence a crime when it happens inside a marriage?", "Yes, it is a crime whoever does it", ["No, it is a private family matter", "Only if there are witnesses",
     "Only in Scotland"], "Anyone who is violent towards their partner can be prosecuted."),
    ("What happens if you complain about the police in England and Wales and are not satisfied?", "You can go to the Independent Office for Police Conduct", ["You must accept the result",
     "You can ask the monarch", "You can go to the House of Lords"], "In Scotland it is the Police Investigations and Review Commissioner, and in Northern Ireland the Police Ombudsman."),
    ("Are judges independent?", "Yes, they are independent of the government", ["No, the Prime Minister tells them what to decide", "No, they are elected by MPs",
     "Only in Scotland"], "Judges can decide that the government has acted unlawfully."),
    ("What is the difference between criminal law and civil law?", "Criminal law covers crimes punished by the state; civil law settles disputes between people or organisations",
     ["There is no difference", "Civil law covers only murder", "Criminal law covers only debts"], "For example, theft is criminal; a dispute with a landlord is civil."),
    ("Who usually decides the sentence in the Crown Court?", "The judge", ["The jury", "The victim", "The police"], "The jury decides whether the defendant is guilty or not guilty."),
]
LAW_TF = [
    "a jury in England has [12|15|10|21] members",
    "a criminal jury in Scotland has [15|12|10|6] members",
    "youth courts hear cases for people aged [10 to 17|5 to 12|18 to 21|16 to 25]",
    "magistrates are usually [unpaid volunteers|full-time paid lawyers|police officers|MPs]",
    "the number to call the police when it is not an emergency is [101|999|111|112]",
    "the small claims procedure in England and Wales covers claims of up to [£10,000|£1,000|£100,000|£500]",
    "serious criminal cases in England are heard in the [Crown Court|magistrates’ court|county court|youth court]",
    "the most serious criminal cases in Scotland are heard in the [High Court of Justiciary|Sheriff Court|Justice of the Peace Court|county court]",
    "in Scotland, young people who commit offences are usually dealt with by the [Children’s Hearings System|Crown Court|youth court|House of Lords]",
    "the European Convention on Human Rights was drawn up by the [Council of Europe|European Union|United Nations|Commonwealth]",
    "the Human Rights Act was passed in [1998|1948|1689|2010]",
    "complaints about the police in Northern Ireland can be made to the [Police Ombudsman|Speaker|First Minister|Home Secretary]",
    "people are selected for jury service from the [electoral register|telephone directory|census|police records]",
    "Police and Crime Commissioners are [elected|appointed by the monarch|chosen by judges|chosen by MPs]",
    "the Equality and Human Rights Commission works to [protect people from discrimination|run elections|collect taxes|train police officers]",
    "it is a crime to sell tobacco products to anyone under [18|16|21|14]",
    ("Everyone in the UK, including the government, must obey the law.", "Members of Parliament do not have to obey the law."),
    ("In the Crown Court, the jury decides whether a person is guilty and the judge decides the sentence.", "In the Crown Court, the jury decides how long the prison sentence is."),
]

# ================================================================ 4. everyday life, rights and the UK in the world
WORLD = [("the United Nations", "an organisation of countries that works to prevent war and promote peace and security"),
         ("NATO", "a group of countries that have agreed to help each other if they are attacked"),
         ("the Commonwealth", "an association of countries, most of which were once part of the British Empire"),
         ("the Council of Europe", "an organisation of European countries that drew up the European Convention on Human Rights")]
NUM = [("999 or 112", "emergency services"), ("111", "NHS advice when it is not an emergency"), ("101", "the police when it is not an emergency")]
LIFE_GROUPS = {
    "a tax or contribution paid by many people": ["income tax", "National Insurance", "council tax", "VAT on goods and services"],
    "something you need to drive a car on public roads": ["a valid driving licence", "motor insurance", "vehicle tax", "an MOT certificate if the car is old enough"],
    "a way to help your community": ["volunteering", "giving blood", "joining a neighbourhood watch scheme", "serving as a school governor"],
}
LIFE_QA = [
    ("How is income tax paid by most employees?", "It is taken from their pay by the employer through Pay As You Earn (PAYE)", ["They pay it in cash at a post office",
     "They pay it once every five years", "Their bank pays it from their savings"], "Self-employed people complete a self-assessment tax return."),
    ("Which organisation collects income tax?", "HM Revenue and Customs (HMRC)", ["The Bank of England", "The Home Office", "Local councils"],
     "Council tax, a local tax, is collected by local councils."),
    ("What do National Insurance contributions help to pay for?", "State benefits, such as the State Pension, and the NHS", ["Only the armed forces", "Private schools",
     "The Royal Family"], "Most working people pay them; you need a National Insurance number."),
    ("What is council tax?", "A local tax paid by people who live in a house or flat, to fund local services", ["A tax on income", "A tax on cars", "A tax only for businesses"],
     "Single people living alone can get a discount."),
    ("At what age can you drive a car on public roads in the UK?", "17", ["16", "18", "21"], "You need a provisional licence and must be supervised until you pass the test."),
    ("When does a car need an MOT test in Great Britain?", "Every year once it is three years old", ["Every month", "Only when it is sold", "Once every ten years"],
     "In Northern Ireland the first test is when the car is four years old."),
    ("How do you get treatment from a family doctor (GP)?", "Register with a local GP surgery", ["Go straight to a hospital", "Call 999", "Ask your MP"],
     "NHS treatment from a GP is free for everyone registered."),
    ("Where are NHS prescriptions free for everyone?", "Scotland, Wales and Northern Ireland", ["England only", "All of the UK", "Nowhere in the UK"],
     "In England many people, such as children and people aged 60 and over, get free prescriptions."),
    ("Who set up the NHS in 1948?", "The Labour government, with Aneurin (Nye) Bevan as Minister of Health", ["Winston Churchill", "Queen Victoria", "Margaret Thatcher"],
     "It provides health care that is free at the point of use for most services."),
    ("At what age must children in England, Scotland and Wales start full-time education?", "5", ["3", "7", "4 in all of the UK"], "In Northern Ireland children start at 4."),
    ("Until what age must young people in England stay in education or training?", "18", ["16", "15", "21"], "They can stay at school, go to college or do an apprenticeship."),
    ("What is the minimum age for most part-time jobs for children?", "13", ["10", "16", "8"], "There are strict rules on the hours and type of work, to protect their health and education."),
    ("What is the UK’s role in the United Nations Security Council?", "It is one of the five permanent members", ["It has never been a member", "It chairs it permanently",
     "It is a member every ten years"], "The other permanent members are China, France, Russia and the USA."),
    ("Who is the head of the Commonwealth?", "King Charles III", ["The Prime Minister", "The Secretary-General of the UN", "The President of the EU"],
     "Membership is voluntary; the Commonwealth supports democracy, human rights and the rule of law."),
    ("When did the UK leave the European Union?", "31 January 2020", ["23 June 2016", "1 January 1973", "29 March 2019"], "The UK held a referendum in 2016 and left in 2020."),
    ("What should you do if you find a fire in your home?", "Get everyone out and call 999", ["Try to put it out with water at once", "Call 101", "Open all the windows"],
     "Fitting a smoke alarm on each floor of your home can save lives."),
    ("What can you do to look after the environment?", "Recycle as much of your waste as you can", ["Leave rubbish in the street", "Burn plastic in the garden",
     "Throw litter in rivers"], "Dropping litter is a criminal offence and can lead to a fine."),
    ("Which of these can people do from the age of 17?", "Give blood", ["Vote in general elections", "Stand to be an MP", "Buy alcohol"],
     "Blood and organ donation save many lives. In England, Wales and Scotland, most adults are organ donors unless they opt out."),
    ("Do you need a TV licence to watch live television?", "Yes, every home that watches or records live TV needs one", ["No, TV is always free", "Only for colour televisions",
     "Only if you watch films"], "A licence is also needed to use BBC iPlayer."),
]
LIFE_TF = [
    "the NHS was set up in [1948|1918|1968|1999]",
    "the number for NHS advice when it is not an emergency is [111|101|999|112]",
    "you must be at least [17|16|18|21] to drive a car on public roads",
    "in Great Britain cars need an MOT test once they are [three years old|one year old|ten years old|five years old]",
    "in Northern Ireland cars need an MOT test once they are [four years old|two years old|ten years old|six months old]",
    "income tax is collected by [HM Revenue and Customs|the Bank of England|local councils|the Home Office]",
    "most employees pay income tax through [PAYE|council tax|VAT|self-assessment only]",
    "council tax pays for [local services|the army|the NHS only|the Royal Family]",
    "children in Northern Ireland start school at the age of [4|5|6|7]",
    "the UK is one of the [five|ten|two|fifteen] permanent members of the UN Security Council",
    "NATO members agree to help each other if one of them is [attacked|in debt|holding an election|hit by a flood]",
    "the head of the Commonwealth is [King Charles III|the Prime Minister|the Secretary-General of the UN|the Archbishop of Canterbury]",
    "the UK left the European Union in [2020|2016|1973|2010]",
    "the UK joined the European Economic Community in [1973|1957|1990|2001]",
    "the Council of Europe is [separate from the European Union|part of the European Union|a UK government department|the same as the Commonwealth]",
    "you can give blood from the age of [17|21|13|25]",
    "prescriptions are free for everyone in Scotland, Wales and [Northern Ireland|England|London|the Channel Islands]",
    "dropping litter is [a criminal offence that can lead to a fine|allowed in parks|only an offence at night|only illegal for drivers]",
    ("Most dental and optician services in England are not free for adults.", "All NHS dental treatment is free for every adult."),
    ("If you are self-employed you must fill in a self-assessment tax return.", "Self-employed people never pay income tax."),
]


WHO_TO = [
    ("Your rubbish has not been collected for two weeks.", "Contact your local council"),
    ("You want your MP to know your view on a new law.", "Write to your MP or go to their surgery"),
    ("You think a police officer treated you badly in England.", "Complain to the police or to the Independent Office for Police Conduct"),
    ("You have not been paid the national minimum wage.", "Contact HM Revenue and Customs"),
    ("You need free advice about a debt.", "Go to Citizens Advice"),
    ("You see a house on fire.", "Call 999"),
    ("You feel unwell, it is not an emergency, and your GP surgery is closed.", "Call 111"),
    ("Someone has stolen your bike and the thief has gone.", "Call 101 to report it to the police"),
    ("You want to be able to vote.", "Register on the electoral register"),
    ("You are starting work and need to pay tax and National Insurance.", "Get a National Insurance number"),
    ("You have moved to a new area and need a doctor.", "Register with a local GP surgery"),
    ("A shop refuses to repair a faulty washing machine you bought last month.", "Get advice about your consumer rights"),
]
CASES = [
    ("Someone is carrying a knife in the street without a good reason.", "c"), ("A shop sells cigarettes to a 15-year-old.", "c"),
    ("A man forces his daughter to marry against her will.", "c"), ("A driver is over the drink-drive limit.", "c"),
    ("A man is violent towards his wife at home.", "c"), ("Someone shouts racist abuse at a neighbour.", "c"),
    ("Someone breaks into a car and steals a radio.", "c"), ("An adult buys alcohol for a 16-year-old.", "c"),
    ("A landlord refuses to repair a broken boiler as the tenancy agreement says.", "v"), ("A shop will not refund faulty goods.", "v"),
    ("A customer does not pay a builder for finished work.", "v"), ("An employer dismisses a worker unfairly.", "v"),
    ("Two neighbours disagree about where their garden boundary is.", "v"), ("A company owes a supplier money for goods delivered.", "v"),
]

G_PARL = {
    "something the monarch does": ["opens each new session of Parliament", "gives Royal Assent to new laws", "appoints the Prime Minister",
                                   "meets the Prime Minister regularly", "represents the UK at home and abroad", "welcomes foreign heads of state on state visits"],
    "something the House of Lords does": ["checks laws passed by the House of Commons", "suggests amendments to laws", "includes life peers and bishops",
                                          "has members who are not elected", "includes some hereditary peers", "can delay but not usually stop laws from the Commons"],
    "something the House of Commons does": ["has 650 elected MPs", "debates and makes new laws", "holds Prime Minister’s Questions every week",
                                            "is chaired by the Speaker", "is the more important of the two Houses", "has members who represent constituencies"],
    "something the Prime Minister does": ["leads the government", "appoints the members of the Cabinet", "answers questions in Parliament every week",
                                          "lives at 10 Downing Street", "uses Chequers as a country house"],
}
G_POWER = {
    "a power of the Scottish Parliament": ["education in Scotland", "health services in Scotland", "policing in Scotland", "civil and criminal law in Scotland",
                                           "housing in Scotland", "some income tax rates in Scotland"],
    "a power kept by the UK Parliament": ["defence and the armed forces", "foreign affairs", "immigration", "the UK’s currency", "relations with the European Union",
                                          "the nationality law of the UK"],
}
G_COUNCIL = {
    "a service usually provided by local councils": ["collecting rubbish", "running public libraries", "social services", "planning permission for buildings",
                                                     "maintaining local roads", "providing some housing", "parks and leisure centres"],
    "a responsibility of the UK government": ["the armed forces", "foreign policy", "the Royal Mint", "passports", "immigration control", "the national budget"],
}
G_VOTER = {
    "someone who can vote in a UK general election": ["a British citizen aged 18 living in the UK", "an Irish citizen aged 25 living in the UK",
                                                       "a qualifying Commonwealth citizen aged 30 living in the UK", "a British citizen aged 70 living in the UK"],
    "someone who cannot vote in a UK general election": ["a member of the House of Lords", "a British citizen aged 16", "a tourist from the USA on holiday",
                                                         "a French citizen living in the UK"],
}
G_ELEC = {
    "something you find at an election": ["a polling station", "a ballot paper", "a ballot box", "a polling card", "a candidate"],
    "a way to vote": ["in person at a polling station", "by post", "by proxy, when someone votes for you"],
    "a way to contact your MP": ["writing a letter", "going to their surgery", "phoning their office", "sending an email"],
}
G_CRIME = {
    "a criminal offence": ["carrying a weapon", "selling tobacco to someone under 18", "buying alcohol for someone under 18", "forcing someone to marry",
                          "female genital mutilation", "drink-driving", "domestic violence", "racial harassment", "theft", "criminal damage", "dropping litter"],
    "a matter for the civil courts": ["a dispute with a landlord about repairs", "a dispute about faulty goods you bought", "an unpaid debt",
                                      "unfair dismissal from work", "a disagreement over a garden boundary", "a claim for compensation after an accident"],
}
G_RIGHTS = {
    "a right in the European Convention on Human Rights": ["the right to life", "freedom from torture", "freedom from slavery", "the right to a fair trial",
                                                           "freedom of thought, conscience and religion", "freedom of expression", "the right to liberty and security"],
    "a duty of the police": ["protecting life and property", "preventing disturbances", "preventing and detecting crime", "helping people in an emergency"],
}
G_COURTS = {
    "a court in Scotland": ["the Sheriff Court", "the High Court of Justiciary", "a Justice of the Peace Court", "the Court of Session"],
    "a court in England and Wales": ["the Crown Court", "a magistrates’ court", "the county court", "a youth court"],
}
G_TAX = {
    "a tax or contribution paid by many people": ["income tax", "National Insurance", "council tax", "VAT on goods and services"],
    "something you need to drive a car on public roads": ["a valid driving licence", "motor insurance", "vehicle tax", "an MOT certificate if the car is old enough"],
    "a way to help your community": ["volunteering", "giving blood", "joining a neighbourhood watch scheme", "serving as a school governor", "helping at a local charity",
                                     "registering as an organ donor"],
    "a way to look after the environment": ["recycling your waste", "walking or cycling short journeys", "using public transport", "saving energy at home",
                                            "buying food grown locally"],
}
G_WORLD = {
    "a member of the Commonwealth": ["Canada", "Australia", "India", "New Zealand", "Jamaica", "Nigeria", "South Africa", "Kenya", "Ghana", "Pakistan", "Malaysia", "Singapore"],
    "a country that is not in the Commonwealth": ["the USA", "France", "Japan", "Germany", "China", "Brazil", "the Republic of Ireland", "Egypt"],
}
G_UNSC = {
    "a permanent member of the UN Security Council": ["the UK", "the USA", "France", "Russia", "China"],
    "a country that is not a permanent member of the UN Security Council": ["Germany", "Japan", "India", "Brazil", "Canada", "Italy"],
}


def grp(d, w1=10, w2=6):
    return [(w1, C.one_of(d)), (w2, C.odd_out(d))]


def case_maker(R, lv):
    t, k = R.choice(CASES)
    from sci_common import item
    a = {'c': 'A criminal matter', 'v': 'A civil matter'}[k]
    w = ['A civil matter' if k == 'c' else 'A criminal matter', 'Not covered by any law', 'A matter for the House of Lords']
    return item('Is this a criminal or a civil matter? <i>%s</i>' % t, a, w, ('It is a crime, dealt with by the police and the criminal courts.' if k == 'c' else 'It is a dispute between people or organisations, settled in the civil courts.'))


UNITS = [
    U("the-monarchy-and-parliament", 1, "The Monarchy and Parliament: Life in the UK Test Practice", "Monarchy and Parliament",
      "Life in the UK test practice on the constitutional monarchy, the role of the King, the House of Commons and House of Lords, the Prime Minister, the Cabinet and the opposition.",
      "King reigns, Parliament governs", "The constitution, the King’s role, 650 MPs, the House of Lords, the Speaker, the Prime Minister and Cabinet, the opposition and the civil service.",
      "The UK government: the monarchy, Parliament and the Prime Minister",
      ["The UK is a <b>parliamentary democracy</b> with a <b>constitutional monarch</b>. The King is head of state; Parliament makes the laws.",
       "The <b>House of Commons</b> has <b>650 elected MPs</b>. The <b>House of Lords</b> is not elected and checks laws. The Commons is the more important House.",
       "Know the jobs: <b>Chancellor</b> = economy, <b>Home Secretary</b> = crime, police, immigration, <b>Foreign Secretary</b> = other countries, <b>Speaker</b> = keeps order."],
      [("Who keeps order during debates in the House of Commons?", ["MPs choose one of themselves in a secret ballot", "That person is neutral"], "The Speaker")],
      ["Thinking the House of Lords is elected.", "Mixing up the Home Secretary and the Foreign Secretary.", "Thinking the monarch makes the laws."],
      [("Do I need to know the current Prime Minister?", "The test asks about roles, not about who holds them. Learn what the Prime Minister, ministers and the Speaker do."),
       ("What is the King’s Speech?", "At the start of each session of Parliament the King reads out the government’s plans for new laws.")],
      dict(qa=PARL_QA, tf=PARL_TF, topic="the monarchy and Parliament", w_roman=4, w_count=2),
      [(20, C.people(ROLE, "Who %s?", "What does %s do?"))] + grp(G_PARL, 14, 8) + [
       (8, C.pairs(WHERE, "What is %s?", "What is %s called?", "%s is %s."))]),
    U("elections-and-devolution", 2, "Elections and Devolution: Life in the UK Test Practice", "Elections and Devolution",
      "Life in the UK test practice on general elections and voting, the electoral register, the Scottish Parliament, the Senedd and the Northern Ireland Assembly, local councils and political parties.",
      "Register first, then vote", "First past the post, by-elections, who can vote, polling stations, devolution to Scotland, Wales and Northern Ireland, and local councils.",
      "Democracy in the UK: elections, devolved government and local government",
      ["A <b>general election</b> is held at least every <b>five years</b>; MPs win by <b>first past the post</b>. A <b>by-election</b> fills a seat when an MP dies or resigns.",
       "To vote you must be on the <b>electoral register</b>. UK, Irish and qualifying Commonwealth citizens aged 18 and over can vote in general elections.",
       "Devolved bodies: <b>Scottish Parliament</b> (Holyrood, Edinburgh), <b>Senedd</b> (Cardiff Bay), <b>Northern Ireland Assembly</b> (Stormont, Belfast)."],
      [("An MP resigns. What happens next?", ["Their constituency has no MP", "A new election is held in that constituency only"], "A by-election")],
      ["Thinking a by-election is a local council election.", "Thinking devolved parliaments are elected by first past the post only.", "Thinking you are on the electoral register automatically."],
      [("Can I vote if I am not a British citizen?", "Irish citizens and qualifying Commonwealth citizens living in the UK can vote in general elections. Other rules apply for local and devolved elections."),
       ("Where can I watch Parliament?", "Debates are open to the public in the galleries of the UK Parliament, the Scottish Parliament, the Senedd and the Northern Ireland Assembly.")],
      dict(qa=ELEC_QA, tf=ELEC_TF, topic="elections and devolution", w_roman=4, w_count=2),
      [(12, C.pairs([(a, b, "x") for a, b in DEVO], "Where does %s meet?", "Which body meets in %s?", "%s meets in %s.")),
       (12, C.pairs([(a, b, "x") for a, b in WHO_TO], "%s What should you do?", None, "%s %s."))]
      + grp(G_VOTER) + grp(G_ELEC) + grp(G_POWER) + grp(G_COUNCIL)),
    U("the-law-courts-and-the-police", 3, "The Law, Courts and the Police: Life in the UK Test Practice", "Law, Courts and Police",
      "Life in the UK test practice on the rule of law, criminal and civil law, the police and complaints, magistrates’ courts, the Crown Court, juries, Scottish courts and human rights.",
      "Criminal or civil? Then which court?", "The duties of the police, criminal and civil law, the courts in each part of the UK, juries, small claims, legal advice and the Human Rights Act.",
      "The law, the courts and the police in the UK",
      ["First decide if it is <b>criminal</b> (a crime against the state, such as carrying a weapon) or <b>civil</b> (a dispute, such as faulty goods or a landlord).",
       "Minor crimes go to a <b>magistrates’ court</b> (a Justice of the Peace Court in Scotland); serious crimes to the <b>Crown Court</b> with a jury of <b>12</b> (<b>15</b> in Scotland).",
       "The police <b>protect life and property, prevent disturbances, and prevent and detect crime</b>. Complaints go to the IOPC in England and Wales."],
      [("A neighbour refuses to pay back £800 they owe you. What kind of case is this?", ["It is a dispute between people, not a crime", "The amount is under £10,000"], "A civil case, using the small claims procedure")],
      ["Mixing up the size of a jury in England (12) and Scotland (15).", "Thinking forced marriage or domestic violence is a private family matter; both are crimes.",
       "Thinking judges follow the government’s orders."],
      [("Are the courts the same in all of the UK?", "No. Scotland has its own legal system, with Sheriff Courts, the High Court of Justiciary and the Children’s Hearings System."),
       ("Where can I get free legal advice?", "Citizens Advice gives free advice. Solicitors charge, but legal aid may help to pay.")],
      dict(qa=LAW_QA, tf=LAW_TF, topic="the law and the courts", w_roman=4, w_count=2),
      [(18, C.pairs([(a, b, "x") for a, b in COURT], "What does %s do?", "Which court %s?", "%s %s.")),
       (12, case_maker)] + grp(G_CRIME, 12, 8) + grp(G_RIGHTS) + grp(G_COURTS) + []),
    U("everyday-life-and-the-uk-in-the-world", 4, "Everyday Life and the UK in the World: Life in the UK Test Practice", "Everyday Life and the World",
      "Life in the UK test practice on tax and National Insurance, driving, the NHS, education, helping your community, the environment, and the UK’s role in the Commonwealth, UN and NATO.",
      "Rights come with responsibilities", "Taxes, driving rules, health care, schools, volunteering, recycling, and the UK in the Commonwealth, the UN and NATO.",
      "Everyday life, responsibilities and the UK in the world",
      ["Know the <b>three taxes</b>: income tax (PAYE, collected by HMRC), National Insurance (for the State Pension and benefits) and council tax (local services).",
       "Know the <b>numbers</b>: 999 or 112 for emergencies, 111 for NHS advice, 101 for the police when it is not urgent.",
       "Know the <b>international groups</b>: the Commonwealth (head: the King), the UN (UK is a permanent Security Council member), NATO and the Council of Europe."],
      [("You have a bad cough on a Sunday but it is not an emergency. Which number should you call?", ["999 is only for emergencies", "NHS advice is on 111"], "111")],
      ["Thinking the Council of Europe is part of the EU.", "Thinking prescriptions are free for everyone in England.", "Mixing up 101 (police, not urgent) and 111 (NHS advice)."],
      [("Do I need to register with a doctor?", "Yes. Register with a local GP surgery soon after you arrive. You may need to show proof of where you live."),
       ("Do I need a UK driving licence?", "If you live in the UK and have a licence from another country, you may be able to use it for a time; check the rules on GOV.UK.")],
      dict(qa=LIFE_QA, tf=LIFE_TF, topic="everyday life in the UK", w_roman=4, w_count=2),
      [(10, C.pairs([(a, b, "x") for a, b in WORLD], "What is %s?", "Which of these is %s?", "%s is %s.")),
       (14, C.pairs([(a, b, "x") for a, b in WHO_TO], "%s What should you do?", None, "%s %s."))]
      + grp(G_TAX, 14, 8) + grp(G_WORLD) + grp(G_UNSC, 6, 4)),
]
