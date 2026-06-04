import random

from django.core.management.base import BaseCommand, CommandError
from django.db.models import Model
from collections import defaultdict
from faker import Faker

from tqdm import tqdm

from dummy.models import Term, Course, Offering, Person, Enrollment, Study

from datetime import date, timedelta, datetime


class Command(BaseCommand):
    help ="populates data"

    def add_arguments(self, parser):
        parser.add_argument("students", nargs="?", type=int, default=100)
        parser.add_argument("years", nargs="?", type=int, default=3)
        parser.add_argument("classes", nargs="?", type=int, default=100)

    def handle(self, *args, **options):
        fake = Faker()
        Faker.seed(4321)
        random.seed(4321)

        Term.objects.all().delete()
        Course.objects.all().delete()
        Offering.objects.all().delete()
        Person.objects.all().delete()
        Enrollment.objects.all().delete()
        Study.objects.all().delete()

        terms = []
        for year in range(2027-options["years"],2027):
            for sem in [2,6]:
                semester = (year-1900)*10+sem
                #terms.append(semester)
                d = date(year, ((sem-2)*2)+1, 15 )
                terms.append( Term.objects.create(name=str(semester), date=d))

        print("terms",terms)

        classes = []
        programs = ["ACADAFF","ACCAD","ACCTMIS","ACEL","AEDECON","AEE","AEROENG","AFAMAST","AGRCOMM","AGSYSMGT","AGSYSMT","AIRSCI","ALLIMED","ANATOMY","ANESTHES","ANIMSCI","ANMLTEC","ANTHROP","ARABIC","ARCH","ART","ARTEDUC","ARTSCOL","ARTSSCI","ASE","ASL","ASTRON","ATHTRNG","ATMOSSC","AVIATION","AVIATN","BCS","BIOCHEM","BIOCHEMP","BIOETHC","BIOLOGY","BIOMEDE","BIOMINF","BIOMSCI","BIOPHRM","BIOPHYS","BIOSCI","BIOSTAT","BIOTECH","BIOWMGT","BMEA","BMI","BSGP","BUSADM","BUSFIN","BUSMGT","BUSMHR","BUSML","BUSOBA","BUSTEC","CATALAN","CBE","CBG","CHBE","CHEM","CHEMPHY","CHINESE","CIRTECH","CIVILEN","CLAS","CLASSICS","CLLC","COMLDR","COMM","COMPSTD","CONSCI","CONSYSM","CONSYSMT","CRPLAN","CRPSOIL","CSCFFS","CSCFMFNS","CSE","CSFMRSM","CSFRST","CSFSNRTS","CSHSPMG","CSTW","CSTXTCL","CZECH","DANCE","DENT","DENTHYG","DESIGN","DNE","DSABLST","EALL","EARTHSC","EARTHSCI","ECE","ECON","EDUCST","EDUPAES","EDUPL","EDUTL","EEOB","EEURLL","EHE","EMERGMED","ENGINEER","ENGLISH","ENGR","ENGRAPH","ENGREDU","ENGRTEC","ENGTECH","ENR","ENTMLGY","ENTOMOL","ENVENG","ENVSCI","ENVSCT","ESCE","ESCFE","ESEADM","ESEPHL","ESEPOL","ESEPSY","ESETEC","ESHESA","ESLTECH","ESPHE","ESQREM","ESQUAL","ESSPED","ESSPSY","ESTEPL","ESWDE","EXP","EXPLORNG","FABENG","FAES","FCSED","FDSCTE","FILMSTD","FMRESM","FRENCH","FRIT","GENBIOL","GENCHEM","GENCOMM","GENED","GENHUM","GENMATH","GENSSC","GENSTDS","GEODSCIE","GEODSCIM","GEOG","GEORGIAN","GEOSCIM","GERMAN","GRADSCH","GRADTDA","GREEK","HCINNOV","HCS","HDFS","HEBREW","HECCREG","HIMS","HINDI","HISTART","HISTORY","HONORS","HORTTEC","HOSPMGT","HSMP","HTHRHSC","HUMANEC","HUMCOL","HUMNNTR","HUNGARIN","HUNGRN","HW","HWIH","IBGP","INDENG","INTMED","INTSTDS","ISE","ISLAM","ITALIAN","JAPANESE","JAPANSE","JEWSHST","KINESIO","KNHES","KNOW","KNPE","KNSFHP","KNSISM","KOREAN","LABBIOSC","LARCH","LATIN","LAW","LING","LINGUIST","MATH","MATSCEN","MBA","MCDBIO","MCR","MDN","MDRNGRK","MEATSCI","MECHENG","MEDCOLL","MEDDIET","MEDIEVAL","MEDLBS","MEDMCIM","MEDREN","MEDTECH","MICRBIO","MICRBIOL","MILSCI","MOLBIOC","MOLBIOCH","MOLGEN","MPSCOL","MUSIC","MVIMG","MVNGIMG","NAVALSC","NELC","NEURO","NEUROGS","NEUROGSP","NEUROSC","NEURSGY","NRSADVN","NRSPRCT","NUCLREN","NURSING","NURSPRCT","OCCTHER","OPTHLMOL","OPTOM","OPTOMTRY","ORIENTAT","OSBP","OTOLARN","OTOLARYN","PATHOL","PDATRICS","PEDS","PERSIAN","PHARMACY","PHARMCL","PHARMCOL","PHILOS","PHR","PHYSICS","PHYSIO","PHYSIOCB","PHYSMED","PHYSTHER","PHYSTHR","PLNTBIO","PLNTPTH","POLISH","POLITSC","PORTGESE","PORTGSE","PSYBHLH","PSYCH","PSYCHTRY","PUBAFRS","PUBHBIO","PUBHEHS","PUBHEPI","PUBHHBP","PUBHHMP","PUBHLTH","PUBPOLM","QUECHUA","RADIOLG","RADIOLGY","RADSCI","RELSTDS","RESPTHER","RESPTHR","RNEWNRG","ROMANIA","ROMANIAN","ROMLING","ROOM","RURLSOC","RUSSIAN","SANSKRIT","SANSKRT","SASIA","SBSCOL","SCANDNAV","SCANDVN","SCHOLAR","SLAVIC","SOCIOL","SOCWORK","SOMALI","SPANISH","SPHHRNG","SRBCROA","STAT","STEP","SUMMARY","SURGERY","SWAHILI","SWEDISH","SXLTYST","TECPHYS","THEATRE","TIBETAN","TURKISH","TXTLCLO","URDU","USAS","UZBEK","VETBIOS","VETCLIN","VETPREV","VISSCI","VMCOLL","VOCEDUC","WELDENG","WGSST","WOMSTDS","YIDDISH","YORUBA","ZULU"]
        for _ in range(options["classes"]):
            cls = random.choice(programs)
            num = random.randint(1000,6000)
            classes.append(Course.objects.create(name=f"{cls}{num}"))

        print("classes", classes)

        offering = defaultdict(list)
        for t in tqdm(terms):
            for c in random.choices(classes, k=int(len(classes)*0.7) ):
                for _ in range(max(int(abs(5 * random.gauss())), 1)):
                    offering[t].append(Offering.objects.create(course=c, term=t, number=random.randint(10000,100000)))

        p_objs = []
        for _ in tqdm(range(options["students"])):
            p_objs.append(Person(name = fake.name()))
        people = Person.objects.bulk_create(p_objs)
        print("people",people)

        for p in tqdm(people):
            enrol_objs = []
            studylength = 8+int(2*random.gauss())
            #print(studylength)
            start = random.randint(0,len(terms)-1)
            #print(p)
            for term in terms[start:start+studylength]:
                #print(term)
                enrolled = random.choices(offering[term],k=random.randint(10,20))
                for e in enrolled:
                    enrol_objs.append(Enrollment(emplid=p, term=term, offering=e))
                #print(enrolled)

            Enrollment.objects.bulk_create(enrol_objs)

            startyear = terms[start].date.year

            study_objs = []
            for study_year in range(startyear, min(startyear+studylength//2,2026)+1):
                changedays = random.choices(list(range(365)),k=random.randint(5,10))

                for day in changedays:
                    for effseq in range(int(abs(random.gauss())+1)):
                        for seq in range(int(abs(2*random.gauss()) + 1)):
                            prog = random.choice(programs)
                            #print(study_year, day, effseq, seq, prog)
                            #Study.objects.create(emplid=p, effdate=(datetime(study_year,1,1)+timedelta(days=day)).date(), effseq=effseq, seq=seq, major=prog)
                            study_objs.append(Study(emplid=p, effdate=(datetime(study_year,1,1)+timedelta(days=day)).date(), effseq=effseq, seq=seq, major=prog))

            Study.objects.bulk_create(study_objs)

            #break



