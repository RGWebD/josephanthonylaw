# All facts sourced in notes.md
NAME='The Law Office of Joseph D. Anthony III'
LEGAL='Law Offices of Joseph D. Anthony, III, P.A.'
ATTY='Joseph D. Anthony III'; ATTY_FULL='Joseph Daniel Anthony III'; SHORT='Joe Anthony'
STREET='1734 Kingsley Ave, Suite 3'; CITY='Orange Park'; REGION='FL'; ZIP='32073'
ADDR=f'{STREET}, {CITY}, {REGION} {ZIP}'
PHONE='(904) 531-9092'; TEL='tel:+19045319092'; FAX='(904) 531-9369'; EMAIL='joe@attorneyjoeanthony.com'
LAT=30.1644464; LNG=-81.7334115
GMAPS='https://www.google.com/maps/place/The+Law+Office+of+Joseph+D.+Anthony+III/@30.1644464,-81.7334115,17z/data=!4m6!3m5!1s0x88e5d0a6f6d1a385:0x21459e8643208df6!8m2!3d30.1644464!4d-81.7334115'
DIRS='https://www.google.com/maps/dir/?api=1&destination=1734+Kingsley+Ave+Suite+3,+Orange+Park,+FL+32073'
MAP_EMBED=f'https://maps.google.com/maps?q={LAT},{LNG}&z=16&output=embed'
HOURS_TXT='Mon–Fri 8:30 AM–5:00 PM'
RATING=5.0; COUNT=3
OLDSITE='https://attorneyjoeanthony.com/'
BAR_URL='https://www.floridabar.org/directories/find-mbr/profile/?num=935440'
BAR={'num':'935440','admitted':'May 8, 1992','admitted_iso':'1992-05-08','year':'1992','school':'Wake Forest University School of Law',
     'status':'Member in good standing · eligible to practice in Florida','sections':['Criminal Law','Family Law'],
     'federal':'U.S. District Court, Middle District of Florida','discipline':'None in the last 10 years','firm':'Private practice · firm size 1'}
SOCIAL=[('Facebook','https://www.facebook.com/231015681824'),('LinkedIn','https://www.linkedin.com/company/attorney-joe-anthony'),('Avvo','https://www.avvo.com/attorneys/32043-fl-joseph-anthony-1296143.html'),('Florida Bar profile',BAR_URL)]
SAMEAS=[GMAPS,OLDSITE,BAR_URL]+[u for _,u in SOCIAL[:3]]+['https://x.com/attyjoeanthony']
SUNBIZ='Florida corporate record: P05000165695, filed Dec 21, 2005 (active)'

# photos: key -> (file, alt, credit)
PH={
 'joe':('joe-anthony-florida-bar-portrait','Portrait of attorney Joseph D. Anthony III','Portrait as published on his website and Florida Bar profile'),
 'room':('office-conference-room','Conference room with a dark table and teal chairs','Photo from the firm’s Google listing'),
 'court':('clay-county-courthouse-green-cove-springs','The Clay County Courthouse in Green Cove Springs, Florida','Clay County Courthouse · photo by Mjrmtg, CC0, via Wikimedia Commons · not the law office'),
 'postcard':('historic-clay-county-courthouse-postcard','Historic postcard of the old Clay County Courthouse in Green Cove Springs','Historic Clay County Courthouse postcard · State Archives of Florida (Florida Memory), public domain, via Wikimedia Commons'),
}
COMMONS={'court':'https://commons.wikimedia.org/wiki/File:Clay_County_Courthouse_(SE_corner).jpg','postcard':'https://commons.wikimedia.org/wiki/File:Clay_County_Courthouse-_Green_Cove_Springs,_Florida_(7535041912).jpg'}

# practice areas (lead text quoted from attorneyjoeanthony.com; notes = short handwritten summaries of the same page)
PRACTICE=[
 {'id':'criminal','tab':'Criminal defense','chip':'I’ve been charged with a crime','src':'criminal.html',
  'lead':'Facing criminal prosecution can be scary, overwhelming, time-consuming and expensive. And every action you take can be crucial to your case and your defense.',
  'more':'His criminal defense page names the courts he works in: Green Cove Springs, Jacksonville, and Clay, Duval, St. Johns, Flagler, Nassau and Putnam counties. Before private practice he spent 13 years with the Public Defender’s Office in St. Johns and Putnam counties.',
  'notes':['Felony & criminal charges','13 yrs, Public Defender’s Office','Courts in 7 NE Florida counties','Bar section: Criminal Law']},
 {'id':'dui','tab':'DUI','chip':'I was arrested for DUI','src':'dui.html',
  'lead':'Charges of driving while intoxicated or driving under the influence can have a serious impact on your life, affecting your job, your family and your future.',
  'more':'His DUI page lists what a conviction can bring: jail time, fines, a suspended or revoked license, or an extended treatment program. His homepage adds that he helps clients with their driving rights under Florida law.',
  'notes':['DUI / DWI charges','License & driving rights','Job, family, future','Time is of the essence']},
 {'id':'family','tab':'Family law','chip':'Divorce, custody or support','src':'family.html',
  'lead':'Finding yourself in a family law dispute can leave you drained, emotionally and financially. But it doesn’t have to.',
  'more':'From divorce settlements to child custody to adoptions, his family law page lists the matters below.',
  'list':['Divorce','Child custody','Child support','Paternity cases','Adoptions','Alimony','Restraining orders','Domestic violence'],
  'notes':['Divorce · custody · support','Paternity · adoption · alimony','Restraining orders','Bar section: Family Law']},
 {'id':'injury','tab':'Personal injury','chip':'I was hurt in an accident','src':'personal-injury.html',
  'lead':'If you’re the victim of personal injury because of an accident or medical malpractice, your every move can impact your case.',
  'more':'Attorney Joe Anthony will help you navigate the complicated bureaucratic processes with insurance companies, hospitals and government agencies.',
  'notes':['Accidents','Medical malpractice','Insurers, hospitals, agencies','Every move matters']},
 {'id':'traffic','tab':'Traffic tickets','chip':'I got a traffic ticket','src':'traffic-tickets.html',
  'lead':'So many of us choose to take the easy way out and simply pay our traffic tickets, without considering the long-term consequences.',
  'more':'Too many violations and you may find yourself facing steep fines, increased insurance rates, suspension or even revocation of your license.',
  'notes':['Tickets & violations','Fines · insurance · points','License suspension','Think before you just pay']},
 {'id':'wills','tab':'Wills & estates','chip':'I need a will or estate plan','src':'wills-estates.html',
  'lead':'Creating a will and planning for your estate are two of the most important proactive legal steps you can take in your lifetime.',
  'more':'In the absence of a will or trust, surviving family members may find themselves entangled in a sticky legal web with high emotional and financial costs. His homepage also mentions help creating a living will.',
  'notes':['Wills','Living wills','Estate planning','Plan ahead for family']},
]
COURTS=['Green Cove Springs','Jacksonville','Clay County','Duval County','St. Johns County','Flagler County','Nassau County','Putnam County']
# bio facts from his website (c. 2014) — shown with a "From his website" chip
BIO=[
 'Joseph D. Anthony was born in New Bern, North Carolina and grew up in Atlanta, Georgia.',
 'Mr. Anthony earned his undergraduate degree from Winthrop University in Rock Hill, SC and his law degree from Wake Forest University in Winston-Salem, NC.',
 'He spent 13 years working for the Public Defender’s Office in St. John’s County and Putnam County including four years handling death penalty cases.',
]
RECORD=[('Over 40 felony trials','From his website (c. 2014)'),('President, St. Johns County Bar Association, 2010','From his website'),
        ('Clay County and Duval County Bar Association member','From his website'),('Florida Association of Criminal Defense Lawyers member','From his website'),
        ('Rotary Club member, Green Cove Springs','From his website')]
REVIEWS=[('Pamela B.','5 years ago',5,'Joe is a awesome attorney. He is very professional . He gets the job done. I am very happy with his quality of work.')]
FAQ=[
 ('Where is the office?',f'The office is at {ADDR}. The Google listing notes a wheelchair-accessible entrance and parking.'),
 ('What are the office hours?','Monday through Friday, 8:30 AM to 5:00 PM. The office is closed Saturday and Sunday.'),
 ('Do I need an appointment?',f'The firm’s Google listing says appointments are recommended. Call {PHONE} to set a time.'),
 ('What kinds of cases does he handle?','His website lists criminal defense, DUI, family law, personal injury, traffic tickets, and wills and estates.'),
 ('Is Joseph D. Anthony III licensed in Florida?','Yes. The Florida Bar’s public directory lists him as a member in good standing, admitted May 8, 1992, with a law degree from Wake Forest University School of Law. He is also admitted to the U.S. District Court for the Middle District of Florida.'),
 ('Which courts does he work in?','His website names Green Cove Springs and Jacksonville, plus Clay, Duval, St. Johns, Flagler, Nassau and Putnam counties.'),
 ('Can I text the office?',f'The Florida Bar directory notes “No Text Messages” for the office number, so please call {PHONE}.'),
 ('Does the form on this site send my information?','No. This is a design preview, and the intake note never leaves your browser. Please call the office to talk about your situation.'),
]
DISCLAIMER='The hiring of a lawyer is an important decision that should not be based solely upon advertisements.'
NOT_ADVICE='Information on this website is general and is not legal advice. Contacting the office or using this site does not create an attorney-client relationship.'
REVIEW_NOTE='Client reviews reflect individual experiences and do not predict the outcome of any matter.'
