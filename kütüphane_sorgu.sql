create table Kitap(
	kitap_id INT IDENTITY(1,1) PRIMARY KEY,
	ISBN varchar(13),
	kitap_adi varchar(50),
	yazar_id int,
	yayin_tarihi date,
	kategori_id int,
	yayin_evi_id int
)

insert into Kitap values('985144011624','To Kill a Mockingbird',1,'1960',1,18)
insert into Kitap values('412161441056','1984',2,'1949',2,2)
insert into Kitap values('565456745489','The Great Gatsby',3,'1925',3,1)
insert into Kitap values('300433903745','Pride and Prejudice',4,'1813',4,3)
insert into Kitap values('307726924369','The Hobbit',5,'1937',5,4)
insert into Kitap values('754757441158','The Da Vinci code',6,'2003',6,6)
insert into Kitap values('884786239146','Moby-Dick',7,'1851',7,5)
insert into Kitap values('643766282431','Jane Eyre',8,'1847',4,2)
insert into Kitap values('069390073608','The Alchemist',9,'1988',10,2)
insert into Kitap values('678928177423','Pal Sokaðý Çocuklarý',10,'1906',1,17)
insert into Kitap values('009587907146','The Road',11,'2006',9,19)
insert into Kitap values('452803123523','Serenat',12,'2011',4,15)
insert into Kitap values('286705402365','The Martian',13,'2011',8,8)
insert into Kitap values('208333631320','Educated',14,'2018',12,20)
insert into Kitap values('859285137124','The Stand',15,'1978',9,22)
insert into Kitap values('856319000105','Jurassic Park',16,'1990',5,27)
insert into Kitap values('694606989721','Ýstanbul Hatýrasý',17,'2008',6,10)
insert into Kitap values('126873076953','Tutunamayanlar',18,'1972',1,28)
insert into Kitap values('488706921982','Çalýkuþu',19,'1922',4,27)
insert into Kitap values('869052567109','Aþk',20,'1943',10,15)
insert into Kitap values('120668801503','Kürk Mantolu Madonna',21,'1954',4,5)
insert into Kitap values('391110857604','Dokuzuncu Hariciye Koðuþu',22,'1930',1,21)
insert into Kitap values('917495071230','Bir Gün Tek Baþýna',23,'1914',13,29)
insert into Kitap values('295464631459','Ýnce Memed',24,'1955',1,5)
insert into Kitap values('920079074060','The Catcher In The Rye',25,'1951',10,5)
insert into Kitap values('547457455850','Harry Potter and The Sorcerer"s Stone',26,'1997',5,5)
insert into Kitap values('774363357809','Brave New World',27,'1932',2,8)
insert into Kitap values('566914271327','The Hunger Games',28,'2008',5,9)
insert into Kitap values('374513295634','The Lord Of The Rings',5,'1954',5,11)
insert into Kitap values('774675389623','A Tale Of Two Cities',29,'1859',13,12)
insert into Kitap values('507680401266','One Hundred Years Of Solitude',30,'1967',1,2)
insert into Kitap values('037894972268','The Fault In Our Stars',31,'2012',4,9)
insert into Kitap values('370942151421','Gone With The Wind',32,'1936',4,12)
insert into Kitap values('180900157943','The Girl with the Dragon Tattoo',33,'2005',4,13)
insert into Kitap values('095800112110','Crime and Punishment',34,'1866',6,3)
insert into Kitap values('010434408407','Saatleri Ayarlama Enstitüsi',35,'1961',14,14)
insert into Kitap values('831178058057','The Kite Runner',36,'2003',1,16)
insert into Kitap values('981093031030','The Brothers Karamazov',34,'1880',10,30)
insert into Kitap values('990719829815','The Grapes of Wrath',37,'1939',1,18)
insert into Kitap values('703127673672','The Chronicles of Narnia',38,'1950',5,3)
insert into Kitap values('490375841840','The Road Less Traveled',39,'1978',15,19)
insert into Kitap values('357650231230','The Girl on The Train',40,'2015',11,20)
insert into Kitap values('465561879878','The Picture Dorian Gray',41,'1890',10,12)
insert into Kitap values('165563406405','The Book Thief',42,'2005',1,22)
insert into Kitap values('084045148147','The Outsiders',43,'1967',1,9)
insert into Kitap values('243424807806','A Clockwork Orange',44,'1962',7,3)
insert into Kitap values('445906412411','The Old Men And The Sea',45,'1952',10,23)
insert into Kitap values('997643143142','Wuthering Heights',46,'1847',4,12)
insert into Kitap values('060306177176','A Song of Ice and Fire',47,'1996',5,24)
insert into Kitap values('753028954563','The Little Prince',48,'1943',10,12)

create table Yazar(
	yazar_id INT IDENTITY(1,1) PRIMARY KEY,
	ad varchar(50),
	soyad varchar(50),
	ulke varchar(50),
	cinsiyet varchar(10)
)

insert into Yazar values('Harper','Lee','ABD','K')
insert into Yazar values('George','Orwell','Ýngiltere','E')
insert into Yazar values('F. Scott','Fitzgerald','ABD','E')
insert into Yazar values('Jane','Austen','Ýngiltere','K')
insert into Yazar values('J.R.R.','Tolkien','Ýngiltere','E')
insert into Yazar values('Dan','Brown','ABD','E')
insert into Yazar values('Herman','Melville','ABD','E')
insert into Yazar values('Charlotte','Bronte','Ýngiltere','K')
insert into Yazar values('Paulo','Coelho','Brezilya','E')
insert into Yazar values('Ferenc','Molnar','Macaristan','E')
insert into Yazar values('Cormac','McCarthy','ABD','E')
insert into Yazar values('Zülfü','Livaneli','Türkiye','E')
insert into Yazar values('Andy','Weir','ABD','E')
insert into Yazar values('Tara','Westover','ABD','K')
insert into Yazar values('Stephen','King','ABD','E')
insert into Yazar values('Michael','Crichton','ABD','E')
insert into Yazar values('Ahmet','Ümit','Türkiye','E')
insert into Yazar values('Oðuz','Atay','Türkiye','E')
insert into Yazar values('Reþat Nuri','Güntekin','Türkiye','E')
insert into Yazar values('Elif','Þafak','Türkiye','K')
insert into Yazar values('Sabahattin','Ali','Türkiye','E')
insert into Yazar values('Peyami','Safa','Türkiye','E')
insert into Yazar values('Vedat','Türkali','Türkiye','E')
insert into Yazar values('Yaþar','Kemal','Türkiye','E')
insert into Yazar values('J.D.','Salinger','ABD','E')
insert into Yazar values('J.K.','Rowling','Ýngiltere','K')
insert into Yazar values('Aldous','Huxley','Ýngiltere','E')
insert into Yazar values('Suzanne','Collins','ABD','K')
insert into Yazar values('Charles','Dickens','Ýngiltere','E')
insert into Yazar values('Gabriel Garcia','Marquez','Kolombiya','E')
insert into Yazar values('John','Green','ABD','E')
insert into Yazar values('Margaret','Mitchell','ABD','K')
insert into Yazar values('Stieg','Larsson','Ýsveç','E')
insert into Yazar values('Fyodor','Dostoevsky','Rusya','E')
insert into Yazar values('Ahmet Hamdi','Tanpýnar','Türkiye','E')
insert into Yazar values('Khaled','Hossaini','Afganistan','E')
insert into Yazar values('John','Steinbeck','ABD','E')
insert into Yazar values('C.S.','Lewis','Ýngiltere','E')
insert into Yazar values('M. Scott','Peck','ABD','E')
insert into Yazar values('Paula','Hawkins','Ýngiltere','K')
insert into Yazar values('Oscar','Wilde','Ýrlanda','E')
insert into Yazar values('Alex','Michaelides','Ýngiltere','E')
insert into Yazar values('S.E.','Hinton','ABD','K')
insert into Yazar values('Anthony','Burgess','Ýngiltere','E')
insert into Yazar values('Ernest','Hemingway','ABD','E')
insert into Yazar values('Emily','Bronte','Ýngiltere','K')
insert into Yazar values('George R.R.','Martin','ABD','E')
insert into Yazar values('Antoine de','Saint-Exupéry','Fransa','E')

create table Yayinevi (
    yayin_evi_id INT IDENTITY(1,1) PRIMARY KEY,
    yayin_evi_adi varchar(50),
    yayin_evi_e_posta varchar(50),
    yayin_evi_telefon varchar(15),
    yayin_evi_adres varchar(200)
);
insert into Yayinevi values('Engin','asandbach0@scribd.com','(255) 7171041','Ýl: Ýstanbul, Ýlçe: Beþiktaþ, Bina No: 123, Sokak: Yýldýz Caddesi, Mahalle: Levent, Posta Kodu: 34330')
insert into Yayinevi values('Can Yayýnlarý','thiggen1@slate.com','(229) 4421583','Ýl: Ankara, Ýlçe: Çankaya, Bina No: 456, Sokak: Atatürk Bulvarý, Mahalle: Kocatepe, Posta Kodu: 06550')
insert into Yayinevi values('Türkiye Ýþ Bankasý Kültür Yayýnlarý','srallings2@ftc.gov','(295) 8041532','Ýl: Ýzmir, Ýlçe: Konak, Bina No: 789, Sokak: Gazi Bulvarý, Mahalle: Alsancak, Posta Kodu: 35220')
insert into Yayinevi values('Nüans','pmcilvoray3@hubpages.com','(602) 3399569','Ýl: Bursa, Ýlçe: Osmangazi, Bina No: 1011, Sokak: Cumhuriyet Caddesi, Mahalle: Çekirge, Posta Kodu: 16070')
insert into Yayinevi values('Yapý Kredi','ssayburn4@whitehouse.gov','(651) 8802282','Ýl: Adana, Ýlçe: Seyhan, Bina No: 1213, Sokak: Ýnönü Caddesi, Mahalle: Yüreðir, Posta Kodu: 01120')
insert into Yayinevi values('Altýn Kitaplar','sabbet5@upenn.edu','(787) 7715763','Ýl: Antalya, Ýlçe: Muratpaþa, Bina No: 1415, Sokak: Dumlupýnar Bulvarý, Mahalle: Konyaaltý, Posta Kodu: 07050')
insert into Yayinevi values('Scholastic','nmapplethorpe6@vimeo.com','(461) 5815895','Ýl: Konya, Ýlçe: Meram, Bina No: 1617, Sokak: Mevlana Caddesi, Mahalle: Karatay, Posta Kodu: 42030')
insert into Yayinevi values('Ýthaki Yayýnlarý','gwren7@goodreads.com','(375) 1462413','Ýl: Kayseri, Ýlçe: Melikgazi, Bina No: 1819, Sokak: Talas Yolu, Mahalle: Talas, Posta Kodu: 38070')
insert into Yayinevi values('Pegasus Yayýnlarý','kmcquin8@tamu.edu','(377) 3720948','Ýl: Trabzon, Ýlçe: Ortahisar, Bina No: 2021, Sokak: Atatürk Caddesi, Mahalle: Meydan, Posta Kodu: 61100')
insert into Yayinevi values('Everest','rwithull9@studiopress.com','(280) 2447860','Ýl: Samsun, Ýlçe: Ýlkadým, Bina No: 2223, Sokak: Ýstiklal Caddesi, Mahalle: Atakum, Posta Kodu: 55100')
insert into Yayinevi values('Metis Yayýnlarý','wlukinsa@nymag.com','(143) 4960034','Ýl: Eskiþehir, Ýlçe: Tepebaþý, Bina No: 2425, Sokak: Yunus Emre Bulvarý, Mahalle: Odunpazarý, Posta Kodu: 26130')
insert into Yayinevi values('Karbon Kitaplar','ssherb@discuz.net','(563) 9088758','Ýl: Mersin, Ýlçe: Akdeniz, Bina No: 2627, Sokak: Ýstiklal Caddesi, Mahalle: Mezitli, Posta Kodu: 33100')
insert into Yayinevi values('Quercus','akittlesc@homestead.com','(272) 3176863','Ýl: Diyarbakýr, Ýlçe: Baðlar, Bina No: 2829, Sokak: Cegerxwin Caddesi, Mahalle: Ofis, Posta Kodu: 21100')
insert into Yayinevi values('Dergah Yayýnlarý','ydunstoned@dropbox.com','(503) 4330294','Ýl: Denizli, Ýlçe: Merkezefendi, Bina No: 3031, Sokak: 29 Ekim Bulvarý, Mahalle: Tavas, Posta Kodu: 20000')
insert into Yayinevi values('Doðan Kitap','lmountcastlee@wix.com','(376) 8905917','Ýl: Þanlýurfa, Ýlçe: Haliliye, Bina No: 3233, Sokak: Atatürk Caddesi, Mahalle: Eyyübiye, Posta Kodu: 63000')
insert into Yayinevi values('Bloomsbury','rdrinkallf@sina.com.cn','(421) 3889475','Ýl: Erzurum, Ýlçe: Yakutiye, Bina No: 3435, Sokak: Palandöken Caddesi, Mahalle: Aziziye, Posta Kodu: 25200')
insert into Yayinevi values('Kapra Yayýnlarý','lheaysmang@cpanel.net','(412) 9209284','Ýl: Kocaeli, Ýlçe: Ýzmit, Bina No: 3637, Sokak: Mehmet Ali Paþa Caddesi, Mahalle: Derince, Posta Kodu: 41000')
insert into Yayinevi values('Sel Yayýnlarý','lfirthh@behance.net','(301) 2778957','Ýl: Hatay, Ýlçe: Antakya, Bina No: 3839, Sokak: Atatürk Caddesi, Mahalle: Ýskenderun, Posta Kodu: 31000')
insert into Yayinevi values('Akaþa Yayýnlarý','nthormwelli@e-recht24.de','(678) 7218547','Ýl: Aydýn, Ýlçe: Efeler, Bina No: 4041, Sokak: Adnan Menderes Bulvarý, Mahalle: Kuþadasý, Posta Kodu: 09000')
insert into Yayinevi values('Random House','egotchj@homestead.com','(144) 7070006','Ýl: Tekirdað, Ýlçe: Merkez, Bina No: 4243, Sokak: Ýsmet Ýnönü Caddesi, Mahalle: Süleymanpaþa, Posta Kodu: 59000')
insert into Yayinevi values('Ötüken','jpressliek@jalbum.net','(455) 7421532','Ýl: Sakarya, Ýlçe: Serdivan, Bina No: 4445, Sokak: Adapazarý Caddesi, Mahalle: Hendek, Posta Kodu: 54600')
insert into Yayinevi values('Martý','jvaslerl@lulu.com','(474) 3733633','Ýl: Balýkesir, Ýlçe: Altýeylül, Bina No: 4647, Sokak: Atatürk Bulvarý, Mahalle: Karesi, Posta Kodu: 10100')
insert into Yayinevi values('Bilgi','mlowcockm@yahoo.co.jp','(246) 5343691','Ýl: Kahramanmaraþ, Ýlçe: Dulkadiroðlu, Bina No: 4849, Sokak: Necip Fazýl Kýsakürek Bulvarý, Mahalle: Onikiþubat, Posta Kodu: 46000')
insert into Yayinevi values('Arkabahçe Yayýncýlýk','abertouloumen@newyorker.com','(244) 1369401','Ýl: Adýyaman, Ýlçe: Merkez, Bina No: 5051, Sokak: Atatürk Caddesi, Mahalle: Sincik, Posta Kodu: 02000')
insert into Yayinevi values('Genç Kaknüs','tflickero@seesaa.net','(428) 2410122','Ýl: Afyonkarahisar, Ýlçe: Merkez, Bina No: 5253, Sokak: Kocatepe Caddesi, Mahalle: Sandýklý, Posta Kodu: 03000')
insert into Yayinevi values('Remzi Kitabevi','gkeaseyp@gizmodo.com','(882) 9064584','Ýl: Ordu, Ýlçe: Altýnordu, Bina No: 5455, Sokak: Atatürk Bulvarý, Mahalle: Fatsa, Posta Kodu: 52000')
insert into Yayinevi values('Ýnkýlap Kitabevi','sdabneyq@sogou.com','(216) 2805198','Ýl: Aksaray, Ýlçe: Merkez, Bina No: 5657, Sokak: Yunus Emre Caddesi, Mahalle: Kýzýlaðaç, Posta Kodu: 68100')
insert into Yayinevi values('Ýletiþim','aphilipetr@bluehost.com','(260) 9417686','Ýl: Kýrýkkale, Ýlçe: Merkez, Bina No: 5859, Sokak: Atatürk Caddesi, Mahalle: Bahþýlý, Posta Kodu: 71000')
insert into Yayinevi values('Ayrýntý Yayýnlarý','pdoomans@diigo.com','(694) 1561779','Ýl: Batman, Ýlçe: Merkez, Bina No: 6061, Sokak: Batman Caddesi, Mahalle: Beþiri, Posta Kodu: 72000')
insert into Yayinevi values('Dionis Yayýnlarý','ttansillt@ocn.ne.jp','(954) 5001708','Ýl: Niðde, Ýlçe: Merkez, Bina No: 6263, Sokak: Hacý Bektaþ Veli Caddesi, Mahalle: Bor, Posta Kodu: 51000')


create table Personel (
	personel_id INT IDENTITY(1,1) PRIMARY KEY,
	personel_ad varchar(50),
	personel_soyadi varchar(50),
	sifre varchar(50)
)
insert into Personel values('Nazlýcan', 'ÖZSÝMÝTÇÝ', 'eY7.t%s4GW')
insert into Personel values('Arya', 'TOPAL', 'fG6/I?$N`GEno')
insert into Personel values('Döne', 'GURBETOÐLU', 'kG7''@PBN|Qk|')
insert into Personel values('Emirhan', 'SELÝM', 'sJ8"A(`xKa5"li')
insert into Personel values('Soner', 'BÖRKLÜ', 'aC1=)3dt')
insert into Personel values('Çetin', 'YILMAZ', 'kW5&3>5tF,LZSE5')
insert into Personel values('Ezgi', 'SUYUR', 'bH4/asru`_3')
insert into Personel values('Hazal', 'KARA', 'cC0,+dz=B')
insert into Personel values('Aykut', 'DEMÝR', 'dH6_)c&Y4nGe}d')
insert into Personel values('Onur', 'KAYA', 'cF0%1GiZcq2jM')

create table Uye (
    uye_id INT IDENTITY(1,1) PRIMARY KEY,
	uye_adi varchar(50),
	üye_soyadý varchar(50),
	üye_telefon_no varchar(50),
	üye_e_posta varchar(50),
	uye_sifre varchar(50),
);
insert into Uye values('Ýrem', 'TEKÝN', '(318) 8032013', 'hburborough0@cnet.com','aG2!BavZHd%aChv@');
insert into Uye values('Serkan', 'AKTAÞ', '(515) 7039644', 'jskullet1@tmall.com','xQ6+WEROg?em721');
insert into Uye values('Büþra', 'ÖZTÜRK', '(918) 9218805', 'wreddell2@youku.com','uZ9@"nS}5},+');
insert into Uye values('Berkay', 'ARIKAN', '(818) 1681115', 'creding3@histats.com','nC3|x43{\');
insert into Uye values('Görkem', 'KOÇAK', '(816) 4007060', 'soxterby4@feedburner.com','gC6%V2h).|@e~+,M');
insert into Uye values('Oktay', 'AKSU', '(875) 1010337', 'kfarrears6@wix.com','dS9_|F(,');
insert into Uye values('Elif', 'CENGÝZ', '(558) 8943941', 'bbeels7@miitbeian.gov.cn','zM0"BY_kH)MU.cv');
insert into Uye values('Yiðit', 'GÜRKAN', '(561) 1615689', 'coscallan8@digg.com','xC5)qpCm4yQ/9t');
insert into Uye values('Zeynep', 'ARSLAN', '(548) 5961459', 'tsimonaitis9@senate.gov','tH4''ZKVkw');
insert into Uye values('Barýþ', 'ÇELÝK', '(818) 4803792', 'ahurriona@bloglovin.com','uH3#{TQ''(@R');
insert into Uye values('Ece', 'KORKMAZ', '(780) 6008656', 'etrigwellb@51.la','fX7!t(,q(rO_|b');
insert into Uye values('Cihan', 'TÜRK', '(975) 3071604', 'gscempc@tripod.com','uD1?to>._C');
insert into Uye values('Melisa', 'AKSOY', '(446) 9186301', 'wbalstond@cnbc.com','mB0!LgpMjc6fXAfL');
insert into Uye values('Esra', 'TOPÇU', '(206) 5638064', 'smacgowane@pagesperso-orange.fr','kM9$VZ/{zWr}ktqA');
insert into Uye values('Merve', 'YILDIZ', '(561) 2432029', 'ztibbs5@xinhuanet.com','hN9~1>MC/8A0a');


create table Kategori(
	kategori_id INT IDENTITY(1,1) PRIMARY KEY,
	kategori_adi varchar(50)
)

insert into Kategori values('Dram')
insert into Kategori values('Distopya')
insert into Kategori values('Trajedi')
insert into Kategori values('Romantizm')
insert into Kategori values('Fantastik')
insert into Kategori values('Polisiye')
insert into Kategori values('Macera')
insert into Kategori values('Bilim Kurgu')
insert into Kategori values('Korku')
insert into Kategori values('Felsefe')
insert into Kategori values('Gerilim')
insert into Kategori values('Biyografi')
insert into Kategori values('Tarihi Kurgu')
insert into Kategori values('Edebi Kurgu')
insert into Kategori values('Kiþisel Geliþim')

create table OduncAlma (
    odunc_id INT IDENTITY(1,1) PRIMARY KEY,
    uye_id INT,
    kitap_id INT,
    AlimTarihi DATE,
    TeslimTarihi DATE,
    FOREIGN KEY (uye_id) REFERENCES Uye(uye_id),
    FOREIGN KEY (kitap_id) REFERENCES Kitap(kitap_id)
);

create table IadeEtme (
    iade_id INT IDENTITY(1,1) PRIMARY KEY,
    odunc_id INT,
	kitap_id INT,
    IadeTarihi DATE,
    CezaMiktari DECIMAL(10, 2),
    FOREIGN KEY (odunc_id) REFERENCES OduncAlma(odunc_id),
	FOREIGN KEY (kitap_id) REFERENCES Kitap(kitap_id)
);

