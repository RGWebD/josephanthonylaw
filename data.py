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
OLD_DOMAIN='attorneyjoeanthony.com'  # never linked from the demo
BAR_URL='https://www.floridabar.org/directories/find-mbr/profile/?num=935440'
BAR={'num':'935440','admitted':'May 8, 1992','admitted_iso':'1992-05-08','year':'1992','school':'Wake Forest University School of Law',
     'status':'Member in good standing · eligible to practice in Florida','sections':['Criminal Law','Family Law'],
     'federal':'U.S. District Court, Middle District of Florida','discipline':'None in the last 10 years','firm':'Private practice · firm size 1'}
SOCIAL=[('Facebook','https://www.facebook.com/231015681824'),('LinkedIn','https://www.linkedin.com/company/attorney-joe-anthony'),('Avvo','https://www.avvo.com/attorneys/32043-fl-joseph-anthony-1296143.html'),('Florida Bar profile',BAR_URL)]
SAMEAS=[GMAPS,BAR_URL]+[u for _,u in SOCIAL[:3]]+['https://x.com/attyjoeanthony']
SUNBIZ='Florida corporate record: P05000165695, filed Dec 21, 2005 (active)'

# photos: key -> (file, alt, credit for footer credits line)
PH={
 'joe':('joe-anthony-florida-bar-portrait','Portrait of attorney Joseph D. Anthony III',''),
 'room':('office-conference-room','Conference room with a dark table and teal chairs',''),
 'court':('clay-county-courthouse-green-cove-springs','The Clay County Courthouse in Green Cove Springs, Florida','Clay County Courthouse photo: Mjrmtg, CC0'),
 'postcard':('historic-clay-county-courthouse-postcard','Historic postcard of the old Clay County Courthouse in Green Cove Springs','Historic courthouse postcard: State Archives of Florida, public domain'),
}
COMMONS={'court':'https://commons.wikimedia.org/wiki/File:Clay_County_Courthouse_(SE_corner).jpg','postcard':'https://commons.wikimedia.org/wiki/File:Clay_County_Courthouse-_Green_Cove_Springs,_Florida_(7535041912).jpg'}
from practice_data import PRACTICE
COURTS=['Green Cove Springs','Jacksonville','Clay County','Duval County','St. Johns County','Flagler County','Nassau County','Putnam County']
# bio (career history only; see notes.md for what was dropped and why)
BIO=[
 'Joseph D. Anthony was born in New Bern, North Carolina, and grew up in Atlanta, Georgia.',
 'He earned his undergraduate degree from Winthrop University in Rock Hill, South Carolina, and his law degree from Wake Forest University in Winston-Salem, North Carolina.',
 'He was admitted to The Florida Bar in 1992 and spent 13 years with the Public Defender’s Office in St. Johns and Putnam counties, including four years handling death penalty cases, before opening his own practice.',
]
RECORD=['Admitted to The Florida Bar, May 8, 1992','13 years with the Public Defender’s Office, St. Johns and Putnam counties','Four years handling death penalty cases','President, St. Johns County Bar Association, 2010','Member of The Florida Bar’s Criminal Law and Family Law sections','Admitted to the U.S. District Court, Middle District of Florida']
REVIEWS=[('Pamela B.','5 years ago',5,'Joe is a awesome attorney. He is very professional . He gets the job done. I am very happy with his quality of work.')]
FAQ=[
 ('Where is the office?',f'The office is at {ADDR}, with a wheelchair-accessible entrance and parking.'),
 ('What are the office hours?','Monday through Friday, 8:30 AM to 5:00 PM. The office is closed Saturday and Sunday.'),
 ('Do I need an appointment?',f'Appointments are recommended. Call {PHONE} to set a time.'),
 ('What kinds of cases does he handle?','Criminal defense, DUI, family law, personal injury, traffic tickets, and wills and estates.'),
 ('Is Joseph D. Anthony III licensed in Florida?','Yes. He is a member in good standing of The Florida Bar, admitted May 8, 1992, with a law degree from Wake Forest University School of Law. He is also admitted to the U.S. District Court for the Middle District of Florida.'),
 ('Which courts does he work in?','Courts across Northeast Florida, including Green Cove Springs and Jacksonville and the courts of Clay, Duval, St. Johns, Flagler, Nassau and Putnam counties.'),
 ('Can I text the office?',f'Please call {PHONE}. The office number does not take text messages.'),
 ('Does the form on this site send my information?','No. The intake note stays in your browser so you can have it in front of you when you call. Please call the office to talk about your situation.'),
]
DISCLAIMER='The hiring of a lawyer is an important decision that should not be based solely upon advertisements.'
NOT_ADVICE='Information on this website is general and is not legal advice. Contacting the office or using this site does not create an attorney-client relationship.'
REVIEW_NOTE='Client reviews reflect individual experiences and do not predict the outcome of any matter.'
