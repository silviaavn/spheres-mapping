# Output Form: Kuapps Spheres - DM

Sumber: `mapping/phdt-data-dictionary-kuapps-spheres-dm.csv`
Dibuat otomatis oleh `scripts/form_output.py` dari kolom `jumlah instance` dan `jumlah code`.
Kolom **Baris** = nomor baris di file CSV sumber, untuk ditelusuri.

File terkait: [`output.md`](../output.md) (konsolidasi semua form) · [`frekuensi-payload.md`](../frekuensi-payload.md) · [`frekuensi-code.md`](../frekuensi-code.md) · [dictionary](../mapping/phdt-data-dictionary-kuapps-spheres-dm.csv)

## Ringkasan

| Item | Jumlah |
|---|---|
| Payload (`jumlah instance` = 1) | 15 |
| Code (`jumlah code` = 1) | 260 |
| Code unik (code + CodeSystem) | 115 |
| Code SP (`http://terminology.kemkes.go.id/sp`) | 238 |
| Variabel BQ (unik) | 0 |
| Variabel raw (variabel dictionary; belum ada file mentah) | 144 |

## Payload

| # | Baris | Resource | Code pembeda | Display | Variabel BQ → Path (baris) |
|---|---|---|---|---|---|
| 1 | 3–36 | Encounter | – | – | _TaskID_ → `Encounter.identifier.value` (3, tanpa BQ)<br>_Tanggal Kunjungan_ → `Encounter.period.start` (11, tanpa BQ)<br>_Puskesmas Pengampu_ → `Encounter.serviceProvider.display` (23, tanpa BQ)<br>_Desa Ampuan_ → `Encounter.location.location.display` (26, tanpa BQ)<br>_Posyandu Ampuan_ → `Encounter.location.location.display` (27, tanpa BQ)<br>_Jenis Kunjungan_ → `Encounter.extension.valueCode` (29, tanpa BQ)<br>_Jenis Tugas_ → `Encounter.reasonCode.coding` (31, tanpa BQ) |
| 2 | 37–51 | Condition | 390906007 | Follow-up encounter | _Jenis Survei_ → `Condition.code.text` (40, tanpa BQ) |
| 3 | 52–63 | Observation | SP001154 | Status Pelaksanaan Kunjungan Rumah | _Apakah kunjungan rumah bisa dilakukan?_ → `Observation.valueCodeableConcept.coding` (54, tanpa BQ) |
| 4 | 64–72 | Consent | SP001123 | Intervensi SPHERES | _Saya telah memperoleh persetujuan dari responden dan/atau anggota keluarga responden untuk mengumpulkan informasi pribadi dan kesehatan, serta mengambil gambar atau foto bersama responden dan/atau rumah responden guna keperluan penyelesaian tugas. Seluruh informasi dan dokumentasi yang dikumpulkan akan digunakan secara bertanggung jawab dan sebaik-baiknya untuk mendukung kepentingan kesehatan masyarakat. Responden dan/atau anggota keluarga responden telah memberikan persetujuan atas pengumpulan informasi dan dokumentasi tersebut._ → `Consent.provision.provision[0].type` (72, tanpa BQ) |
| 5 | 73–83 | Observation | 418138009 | Patient condition finding | _Kondisi Responden_ → `Observation.valueCodeableConcept.coding` (75, tanpa BQ) |
| 6 | 84–102 | Observation | SP001004 | Pindah keluar kabupaten | _Apakah mengetahui alamat baru?_ → `Observation.valueBoolean` (86, tanpa BQ)<br>_Provinsi_ → `Observation.component.valueCodeableConcept.coding` (90, tanpa BQ)<br>_Kabupaten/Kota_ → `Observation.component.valueCodeableConcept.coding` (92, tanpa BQ)<br>_Kecamatan_ → `Observation.component.valueCodeableConcept.coding` (94, tanpa BQ)<br>_Kelurahan_ → `Observation.component.valueCodeableConcept.coding` (96, tanpa BQ) |
| 7 | 103–111 | Observation | 79378-6 | Cause of death | _Penyebab kematian_ → `Observation.valueString` (105, tanpa BQ)<br>_Tanggal meninggal_ → `Observation.effectiveDateTime` (109, tanpa BQ) |
| 8 | 112–124 | Media | – | – | _Foto Bersama Responden_ → `Media.status` (112, tanpa BQ)<br>_Foto Rumah_ → `Media.status` (120, tanpa BQ) |
| 9 | 125–127 | Media | – | – | – |
| 10 | 129–160 | QuestionnaireResponse | https://fhir.kemkes.go.id/sp/Questionnaire/Q00060 | – | _Hasil pengecekan BPJS dari web: https://pasti.bpjs-kesehatan.go.id/cek?_ → `QuestionnaireResponse.item.text` (140, tanpa BQ)<br>_Screenshot hasil pencarian web: https://pasti.bpjs-kesehatan.go.id/cek?_ → `QuestionnaireResponse.item.text` (144, tanpa BQ)<br>_Apakah responden memiliki BPJS Aktif?_ → `QuestionnaireResponse.item.text` (147, tanpa BQ)<br>_Jenis Faskes Tingkat 1 BPJS_ → `QuestionnaireResponse.item.text` (151, tanpa BQ)<br>_Nama Puskesmas Faskes Tingkat 1_ → `QuestionnaireResponse.item.text` (156, tanpa BQ)<br>_Nama Klinik atau Praktik Dokter Mandiri_ → `QuestionnaireResponse.item.text` (159, tanpa BQ) |
| 11 | 162–250 | QuestionnaireResponse | https://fhir.kemkes.go.id/sp/Questionnaire/Q00057 | – | _DMF 01. Apakah benar responden pernah didiagnosis Diabetes Mellitus (DM) sebelumnya?_ → `QuestionnaireResponse.item.text` (173, tanpa BQ)<br>_DMF 02. Apa yang membuat responden tidak rutin ke Puskesmas untuk kontrol DM sebulan sekali?_ → `QuestionnaireResponse.item.text` (177, tanpa BQ)<br>_Merasa sudah sehat_ → `QuestionnaireResponse.item.item.text` (179, tanpa BQ)<br>_Puskesmas jauh dari rumah_ → `QuestionnaireResponse.item.item.text` (183, tanpa BQ)<br>_Tidak ada yang mengantar_ → `QuestionnaireResponse.item.item.text` (187, tanpa BQ)<br>_Tidak ada kendaraan_ → `QuestionnaireResponse.item.item.text` (191, tanpa BQ)<br>_Kerja, tidak bisa izin_ → `QuestionnaireResponse.item.item.text` (195, tanpa BQ)<br>_Antrian Puskesmas terlalu lama_ → `QuestionnaireResponse.item.item.text` (199, tanpa BQ)<br>_Lupa harus kontrol_ → `QuestionnaireResponse.item.item.text` (203, tanpa BQ)<br>_Tidak ada BPJS aktif_ → `QuestionnaireResponse.item.item.text` (207, tanpa BQ)<br>_Biaya berobat mahal_ → `QuestionnaireResponse.item.item.text` (211, tanpa BQ)<br>_Efek samping obat_ → `QuestionnaireResponse.item.item.text` (215, tanpa BQ)<br>_DMF 03. Apakah responden tahu kalau DM yang tidak terkendali (gula darah tinggi) bisa menyebabkan komplikasi seperti gagal ginjal kronis, stroke,dll?_ → `QuestionnaireResponse.item.text` (219, tanpa BQ)<br>_Walau tidak ke Puskesmas, apakah responden rutin kontrol ke fasilitas kesehatan lain? (Minimal sebulan sekali)_ → `QuestionnaireResponse.item.text` (223, tanpa BQ)<br>_Nama Puskesmas yang sering didatangi pasien atau mengadakan kegiatan Prolanis_ → `QuestionnaireResponse.item.text` (231, tanpa BQ)<br>_Tulis nama Posbindu, Klinik, atau RS tempat biasa kontrol._ → `QuestionnaireResponse.item.text` (234, tanpa BQ)<br>_FG. Kondisi responden terhadap kepemilikian/konsumsi obat_ → `QuestionnaireResponse.item.text` (237, tanpa BQ)<br>_FG. Kondisi untuk memfoto obat yang responden punya & konsumsi_ → `QuestionnaireResponse.item.text` (241, tanpa BQ)<br>_FG. Bukti foto obat yang dimiliki_ → `QuestionnaireResponse.item.text` (249, tanpa BQ) |
| 12 | 252–350 | QuestionnaireResponse | https://fhir.kemkes.go.id/sp/Questionnaire/Q00058 | – | _DMA 01. Apakah setelah skrining (pengukuran) gula darah, Anda mengetahui bahwa kadar gula darah Anda tidak normal (tinggi)?_ → `QuestionnaireResponse.item.text` (263, tanpa BQ)<br>_DMA 02. Apakah setelah skrining (pengukuran) gula darah, Anda diinformasikan bahwa kadar gula darah Anda tidak normal (tinggi)?_ → `QuestionnaireResponse.item.text` (267, tanpa BQ)<br>_DMA 03. Apakah petugas yang memeriksa saat itu meminta Anda untuk pergi ke fasilitas kesehatan (Puskesmas) untuk melakukan pemeriksaan konfirmasi, penegakan diagnosis dan mendapatkan obat jika diperlukan?_ → `QuestionnaireResponse.item.text` (271, tanpa BQ)<br>_DMA 04. Pilihlah alasan mana saja dibawah ini yang membuat Anda tidak pergi ke fasilitas kesehatan (Puskesmas) untuk pemeriksaan konfirmasi dan penegakan diagnosis._ → `QuestionnaireResponse.item.text` (275, tanpa BQ)<br>_Menjawab tidak pada 3 pertanyaan sebelumnya_ → `QuestionnaireResponse.item.item.text` (277, tanpa BQ)<br>_Tidak tahu jika hasil pemeriksaan (skrining) abnormal (tinggi)_ → `QuestionnaireResponse.item.item.text` (281, tanpa BQ)<br>_Jarak rumah ke puskesmas terlalu jauh_ → `QuestionnaireResponse.item.item.text` (285, tanpa BQ)<br>_Merasa sehat atau baik-baik saja_ → `QuestionnaireResponse.item.item.text` (289, tanpa BQ)<br>_Merasa takut mengetahui punya penyakit (menderita diabetes mellitus)_ → `QuestionnaireResponse.item.item.text` (293, tanpa BQ)<br>_Merasa bahwa hasil pemeriksaan skrining CKG salah_ → `QuestionnaireResponse.item.item.text` (297, tanpa BQ)<br>_Transportasi sulit_ → `QuestionnaireResponse.item.item.text` (301, tanpa BQ)<br>_Pernah mengalami pelayanan tidak menyenangkan di puskesmas_ → `QuestionnaireResponse.item.item.text` (305, tanpa BQ)<br>_Antrian panjang dan pelayanan lambat_ → `QuestionnaireResponse.item.item.text` (309, tanpa BQ)<br>_Tidak mendapatkan dukungan dari keluarga_ → `QuestionnaireResponse.item.item.text` (313, tanpa BQ)<br>_Ingin mencoba pengobatan alternatif_ → `QuestionnaireResponse.item.item.text` (317, tanpa BQ)<br>_Tidak punya biaya ataupun asuransi BPJS_ → `QuestionnaireResponse.item.item.text` (321, tanpa BQ)<br>_Tidak punya waktu luang_ → `QuestionnaireResponse.item.item.text` (325, tanpa BQ)<br>_Lebih memilih kontrol ke RS atau klinik swasta_ → `QuestionnaireResponse.item.item.text` (329, tanpa BQ)<br>_DMA 05. Apakah anda mengetahui bahwa diabetes mellitus yang tidak diobati dapat menyebabkan komplikasi yang berat seperti stroke atau gagal ginjal?_ → `QuestionnaireResponse.item.text` (333, tanpa BQ)<br>_DG. Kondisi suspek terhadap kepemilikian/konsumsi obat_ → `QuestionnaireResponse.item.text` (337, tanpa BQ)<br>_DG. Kondisi untuk memfoto obat yang suspek punya & konsumsi_ → `QuestionnaireResponse.item.text` (341, tanpa BQ)<br>_DG. Bukti foto obat yang dimiliki_ → `QuestionnaireResponse.item.text` (349, tanpa BQ) |
| 13 | 352–521 | QuestionnaireResponse | https://fhir.kemkes.go.id/sp/Questionnaire/Q00059 | – | _Pilih sesuai kondisi pasien:_ → `QuestionnaireResponse.item.text` (363, tanpa BQ)<br>_TG01. Di rumah sakit mana pasien dirujuk_ → `QuestionnaireResponse.item.answer.item.item.text` (371, tanpa BQ)<br>_TG01. Apakah bukti surat rujukan RS bisa difoto?_ → `QuestionnaireResponse.item.answer.item.item.text` (374, tanpa BQ)<br>_TG01. Alasan surat rujukan tidak bisa difoto_ → `QuestionnaireResponse.item.answer.item.item.text` (378, tanpa BQ)<br>_TG01. Bukti Surat Rujukan_ → `QuestionnaireResponse.item.answer.item.item.text` (383, tanpa BQ)<br>_TG01. Apakah pasien mendapatkan obat dari rumah sakit_ → `QuestionnaireResponse.item.answer.item.item.text` (386, tanpa BQ)<br>_TG01. Kondisi untuk memfoto obat pasien dari rumah sakit_ → `QuestionnaireResponse.item.answer.item.item.text` (390, tanpa BQ)<br>_TG01. Apa alasan pasien tidak mendapat obat dari rumah sakit?_ → `QuestionnaireResponse.item.answer.item.item.text` (398, tanpa BQ)<br>_TG01. Bukti foto obat yang dimiliki_ → `QuestionnaireResponse.item.answer.item.item.text` (410, tanpa BQ)<br>_TG02. Puskesmas mana tempat pasien biasanya berobat, khususnya untuk DM?_ → `QuestionnaireResponse.item.answer.item.item.text` (415, tanpa BQ)<br>_TG02. Apakah pasien sebenarnya mendapat obat dari Puskesmas?_ → `QuestionnaireResponse.item.answer.item.item.text` (418, tanpa BQ)<br>_TG02. Kondisi untuk memfoto obat pasien dari Puskesmas_ → `QuestionnaireResponse.item.answer.item.item.text` (422, tanpa BQ)<br>_TG02. Apa alasan pasien tidak mendapat obat dari Puskesmas?_ → `QuestionnaireResponse.item.answer.item.item.text` (430, tanpa BQ)<br>_TG02. Bukti foto obat yang dimiliki_ → `QuestionnaireResponse.item.answer.item.item.text` (442, tanpa BQ)<br>_TG03. Di Klinik/Praktik Dokter Mandiri mana pasien biasanya berobat_ → `QuestionnaireResponse.item.answer.item.item.text` (447, tanpa BQ)<br>_TG03. Apakah pasien sebenarnya mendapat obat dari Klinik atau Praktik Dokter Mandiri?_ → `QuestionnaireResponse.item.answer.item.item.text` (450, tanpa BQ)<br>_TG03. Kondisi untuk memfoto obat pasien dari Klinik atau Praktik Dokter Mandiri_ → `QuestionnaireResponse.item.answer.item.item.text` (454, tanpa BQ)<br>_TG03. Apa alasan pasien tidak mendapat obat dari Klinik atau Praktik Dokter Mandiri?_ → `QuestionnaireResponse.item.answer.item.item.text` (462, tanpa BQ)<br>_TG03. Bukti foto obat yang dimiliki_ → `QuestionnaireResponse.item.answer.item.item.text` (474, tanpa BQ)<br>_TG04. Dari rumah sakit mana pasien dirujuk balik_ → `QuestionnaireResponse.item.answer.item.item.text` (479, tanpa BQ)<br>_TG04. Apakah bukti surat rujukan balik bisa difoto?_ → `QuestionnaireResponse.item.answer.item.item.text` (482, tanpa BQ)<br>_TG04. Alasan surat rujukan balik tidak bisa difoto_ → `QuestionnaireResponse.item.answer.item.item.text` (486, tanpa BQ)<br>_TG04. Bukti Surat Rujukan Balik_ → `QuestionnaireResponse.item.answer.item.item.text` (491, tanpa BQ)<br>_TG04. Kondisi pasien PRB terhadap obat_ → `QuestionnaireResponse.item.answer.item.item.text` (494, tanpa BQ)<br>_TG04. Kondisi untuk memfoto obat pasien PRB_ → `QuestionnaireResponse.item.answer.item.item.text` (500, tanpa BQ)<br>_TG04. Apa alasan pasien PRB tidak mendapat obat?_ → `QuestionnaireResponse.item.answer.item.item.text` (508, tanpa BQ)<br>_TG04. Bukti foto obat yang dimiliki_ → `QuestionnaireResponse.item.answer.item.item.text` (520, tanpa BQ) |
| 14 | 523–819 | QuestionnaireResponse | https://fhir.kemkes.go.id/sp/Questionnaire/Q00061 | – | _Obat apa saja yang dimiliki pasien?_ → `QuestionnaireResponse.item.text` (534, tanpa BQ)<br>_JO1. Obat yang ada: Metformin_ → `QuestionnaireResponse.item.answer.item.item.text` (546, tanpa BQ)<br>_JO1. Jumlah (butir) metformin yang didapat/ada_ → `QuestionnaireResponse.item.answer.item.item.text` (550, tanpa BQ)<br>_JO1. Signa Metformin_ → `QuestionnaireResponse.item.answer.item.item.text` (556, tanpa BQ)<br>_JO1. Total butir Metformin dalam sehari_ → `QuestionnaireResponse.item.answer.item.item.text` (570, tanpa BQ)<br>_JO1. Tanggal menerima metformin_ → `QuestionnaireResponse.item.answer.item.item.text` (576, tanpa BQ)<br>_JO2. Obat yang ada: Glimepiride_ → `QuestionnaireResponse.item.answer.item.item.text` (581, tanpa BQ)<br>_JO2. Jumlah (butir) Glimepiride yang didapat/ada_ → `QuestionnaireResponse.item.answer.item.item.text` (587, tanpa BQ)<br>_JO2. Signa Glimepiride_ → `QuestionnaireResponse.item.answer.item.item.text` (593, tanpa BQ)<br>_JO2. Total butir Glimepiride dalam sehari_ → `QuestionnaireResponse.item.answer.item.item.text` (607, tanpa BQ)<br>_JO2. Tanggal menerima Glimepiride_ → `QuestionnaireResponse.item.answer.item.item.text` (613, tanpa BQ)<br>_JO3. Obat yang ada: Injeksi Insulin_ → `QuestionnaireResponse.item.answer.item.item.text` (618, tanpa BQ)<br>_JO3. Jumlah pen injeksi yang didapat/ada_ → `QuestionnaireResponse.item.answer.item.item.text` (621, tanpa BQ)<br>_JO3. Jumlah injeksi dalam sehari_ → `QuestionnaireResponse.item.answer.item.item.text` (627, tanpa BQ)<br>_JO3. Dosis per suntik_ → `QuestionnaireResponse.item.answer.item.item.text` (635, tanpa BQ)<br>_JO3. Tanggal menerima injeksi insulin_ → `QuestionnaireResponse.item.answer.item.item.text` (638, tanpa BQ)<br>_JO4. Obat yang ada: Amlodipine_ → `QuestionnaireResponse.item.answer.item.item.text` (643, tanpa BQ)<br>_JO4. Jumlah (butir) Amlodipine yang didapat/ada_ → `QuestionnaireResponse.item.answer.item.item.text` (647, tanpa BQ)<br>_JO4. Signa Amlodipine_ → `QuestionnaireResponse.item.answer.item.item.text` (653, tanpa BQ)<br>_JO4. Total butir Amlodipine dalam sehari_ → `QuestionnaireResponse.item.answer.item.item.text` (667, tanpa BQ)<br>_JO4. Tanggal menerima Amlodipine_ → `QuestionnaireResponse.item.answer.item.item.text` (673, tanpa BQ)<br>_JO5. Obat yang ada: Captopril_ → `QuestionnaireResponse.item.answer.item.item.text` (678, tanpa BQ)<br>_JO5. Jumlah (butir) Captopril yang didapat/ada_ → `QuestionnaireResponse.item.answer.item.item.text` (683, tanpa BQ)<br>_JO5. Signa Captopril_ → `QuestionnaireResponse.item.answer.item.item.text` (689, tanpa BQ)<br>_JO5. Total butir Captopril dalam sehari_ → `QuestionnaireResponse.item.answer.item.item.text` (703, tanpa BQ)<br>_JO5. Tanggal menerima Captopril_ → `QuestionnaireResponse.item.answer.item.item.text` (709, tanpa BQ)<br>_JO6. Obat yang ada: Cadesartan_ → `QuestionnaireResponse.item.answer.item.item.text` (714, tanpa BQ)<br>_JO6. Jumlah (butir) Cadesartan yang didapat/ada_ → `QuestionnaireResponse.item.answer.item.item.text` (720, tanpa BQ)<br>_JO6. Signa Cadesartan_ → `QuestionnaireResponse.item.answer.item.item.text` (726, tanpa BQ)<br>_JO6. Total butir Cadesartan dalam sehari_ → `QuestionnaireResponse.item.answer.item.item.text` (740, tanpa BQ)<br>_JO6. Tanggal menerima Cadesartan_ → `QuestionnaireResponse.item.answer.item.item.text` (746, tanpa BQ)<br>_JO7. Obat yang ada: Bisoprolol_ → `QuestionnaireResponse.item.answer.item.item.text` (751, tanpa BQ)<br>_JO7. Jumlah (butir) Bisoprolol yang didapat/ada_ → `QuestionnaireResponse.item.answer.item.item.text` (756, tanpa BQ)<br>_JO7. Signa Bisoprolol_ → `QuestionnaireResponse.item.answer.item.item.text` (762, tanpa BQ)<br>_JO7. Total butir Bisoprolol dalam sehari_ → `QuestionnaireResponse.item.answer.item.item.text` (776, tanpa BQ)<br>_JO7. Tanggal menerima Bisoprolol_ → `QuestionnaireResponse.item.answer.item.item.text` (782, tanpa BQ)<br>_JO8. Obat yang ada: Spironolakton_ → `QuestionnaireResponse.item.answer.item.item.text` (787, tanpa BQ)<br>_JO8. Jumlah (butir) Spironolakton yang didapat/ada_ → `QuestionnaireResponse.item.answer.item.item.text` (792, tanpa BQ)<br>_JO8. Signa Spironolakton_ → `QuestionnaireResponse.item.answer.item.item.text` (798, tanpa BQ)<br>_JO8. Total butir Spironolakton dalam sehari_ → `QuestionnaireResponse.item.answer.item.item.text` (812, tanpa BQ)<br>_JO8. Tanggal menerima Spironolakton_ → `QuestionnaireResponse.item.answer.item.item.text` (818, tanpa BQ) |
| 15 | 821–866 | QuestionnaireResponse | https://fhir.kemkes.go.id/sp/Questionnaire/Q00062 | – | _Apakah kondisi responden bisa dijadwalkan untuk ke Puskesmas?_ → `QuestionnaireResponse.item.text` (832, tanpa BQ)<br>_Tanggal rencana pemeriksaan ke faskes_ → `QuestionnaireResponse.item.text` (840, tanpa BQ)<br>_Edukasi responden untuk:- Puasa dari jam 12 malam. Bangun tidur tidak makan dan minum yang berasa dan berwarna. - Berlaku bagi kedua kasus, diagnosis atau treatment gap. Minta responden untuk mengulang instruksi untuk memastikan mereka paham._ → `QuestionnaireResponse.item.text` (843, tanpa BQ)<br>_Edukasi responden bahwa:Hasil pemeriksaan di Puskesmas ada 2 kemungkinan. Sakit & sehat. Jelaskan bahwa diajak ke Puskesmas/faskes untuk memastikan keadaan mereka. Jika hasil bagus (sehat), suspek seharusnya lega dan jangan marah kepada pihak faskes. Minta suspek untuk mengulang instruksi untuk memastikan mereka paham._ → `QuestionnaireResponse.item.text` (847, tanpa BQ)<br>_Faskes tujuan untuk kontrol, pemeriksaan dan/atau pengambilan obat_ → `QuestionnaireResponse.item.text` (851, tanpa BQ)<br>_Puskesmas untuk kontrol, pemeriksaan dan/atau pengambilan obat_ → `QuestionnaireResponse.item.text` (857, tanpa BQ)<br>_Nama Rumah Sakit untuk kontrol, pemeriksaan dan/atau pengambilan obat_ → `QuestionnaireResponse.item.text` (860, tanpa BQ)<br>_Nama Klinik atau Praktik Dokter Mandiri untuk kontrol, pemeriksaan dan/atau pengambilan obat_ → `QuestionnaireResponse.item.text` (863, tanpa BQ)<br>_Unique QR Code_ → `QuestionnaireResponse.identifier.value` (865, tanpa BQ) |

### Payload per resource

| Resource | Jumlah |
|---|---|
| QuestionnaireResponse | 6 |
| Observation | 4 |
| Media | 2 |
| Encounter | 1 |
| Condition | 1 |
| Consent | 1 |
| **Total** | **15** |

## Code

| # | Baris | Resource | Path | Code | Display | CodeSystem |
|---|---|---|---|---|---|---|
| 1 | 31 | Encounter | `Encounter.reasonCode.coding` | SP001151 | Diagnosis Gap | http://terminology.kemkes.go.id/sp |
| 2 | 32 | Encounter | `Encounter.reasonCode.coding` | SP001152 | Treatment Gap | http://terminology.kemkes.go.id/sp |
| 3 | 33 | Encounter | `Encounter.reasonCode.coding` | SP001153 | Follow-up Gap | http://terminology.kemkes.go.id/sp |
| 4 | 39 | Condition | `Condition.code.coding` | 390906007 | Follow-up encounter | http://snomed.info/sct |
| 5 | 52 | Observation | `Observation.code.coding` | SP001154 | Status Pelaksanaan Kunjungan Rumah | http://terminology.kemkes.go.id/sp |
| 6 | 54 | Observation | `Observation.valueCodeableConcept.coding` | LA15097-1 | Possible | http://loinc.org |
| 7 | 55 | Observation | `Observation.valueCodeableConcept.coding` | LA4389-8 | Refused | http://loinc.org |
| 8 | 56 | Observation | `Observation.valueCodeableConcept.coding` | LA15185-4 | Unable to complete | http://loinc.org |
| 9 | 57 | Observation | `Observation.valueCodeableConcept.coding` | LA6315-1 | Other than above reasons | http://loinc.org |
| 10 | 64 | Consent | `Consent.category.coding` | SP001123 | Intervensi SPHERES | http://terminology.kemkes.go.id/sp |
| 11 | 73 | Observation | `Observation.code.coding` | 418138009 | Patient condition finding | http://snomed.info/sct |
| 12 | 75 | Observation | `Observation.valueCodeableConcept.coding` | 438949009 | Alive | http://snomed.info/sct |
| 13 | 76 | Observation | `Observation.valueCodeableConcept.coding` | 419099009 | Dead | http://snomed.info/sct |
| 14 | 77 | Observation | `Observation.valueCodeableConcept.coding` | C192586 | Patient Has Moved Away | http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl |
| 15 | 84 | Observation | `Observation.code.coding` | SP001004 | Pindah keluar kabupaten | http://terminology.kemkes.go.id/sp |
| 16 | 88 | Observation | `Observation.dataAbsentReason.coding` | unknown | Unknown | http://terminology.hl7.org/CodeSystem/data-absent-reason |
| 17 | 89 | Observation | `Observation.component.code.coding` | province |  | https://fhir.kemkes.go.id/r4/StructureDefinition/administrativeCode |
| 18 | 91 | Observation | `Observation.component.code.coding` | city |  | https://fhir.kemkes.go.id/r4/StructureDefinition/administrativeCode |
| 19 | 93 | Observation | `Observation.component.code.coding` | district |  | https://fhir.kemkes.go.id/r4/StructureDefinition/administrativeCode |
| 20 | 95 | Observation | `Observation.component.code.coding` | village |  | https://fhir.kemkes.go.id/r4/StructureDefinition/administrativeCode |
| 21 | 103 | Observation | `Observation.code.coding` | 79378-6 | Cause of death | http://loinc.org |
| 22 | 141 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001005 | Data ditemukan | http://terminology.kemkes.go.id/sp |
| 23 | 142 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001006 | Tidak ditemukan | http://terminology.kemkes.go.id/sp |
| 24 | 152 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | 102 | Pusat Kesehatan Masyarakat | http://terminology.kemkes.go.id/CodeSystem/organization-type |
| 25 | 153 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | 103 | Klinik | http://terminology.kemkes.go.id/CodeSystem/organization-type |
| 26 | 154 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | 101 | Praktek mandiri | http://terminology.kemkes.go.id/CodeSystem/organization-type |
| 27 | 224 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001007 | Ya, ke Posbindu | http://terminology.kemkes.go.id/sp |
| 28 | 225 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001008 | Ya, ke Klinik Swasta | http://terminology.kemkes.go.id/sp |
| 29 | 226 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001009 | Ya, ke Rumah Sakit | http://terminology.kemkes.go.id/sp |
| 30 | 227 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001010 | Ya, di kegiatan Prolanis | http://terminology.kemkes.go.id/sp |
| 31 | 228 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001011 | Pasien ternyata rutin kontrol ke PKM | http://terminology.kemkes.go.id/sp |
| 32 | 229 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001012 | Tidak | http://terminology.kemkes.go.id/sp |
| 33 | 238 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001013 | Responden punya dan minum obat | http://terminology.kemkes.go.id/sp |
| 34 | 239 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001014 | Responden tidak pernah atau tidak lagi minum obat | http://terminology.kemkes.go.id/sp |
| 35 | 242 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001015 | Obat bisa difoto seluruhnya | http://terminology.kemkes.go.id/sp |
| 36 | 243 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001016 | Obat bisa difoto sebagian | http://terminology.kemkes.go.id/sp |
| 37 | 244 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001017 | Obat disimpan oleh anggota keluarga lain | http://terminology.kemkes.go.id/sp |
| 38 | 245 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001018 | Obat hilang | http://terminology.kemkes.go.id/sp |
| 39 | 246 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001019 | Obat habis | http://terminology.kemkes.go.id/sp |
| 40 | 247 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001020 | Lupa menyimpan dimana | http://terminology.kemkes.go.id/sp |
| 41 | 338 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001021 | Suspek punya dan minum obat | http://terminology.kemkes.go.id/sp |
| 42 | 339 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001022 | Suspek tidak pernah atau tidak lagi minum obat | http://terminology.kemkes.go.id/sp |
| 43 | 342 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001015 | Obat bisa difoto seluruhnya | http://terminology.kemkes.go.id/sp |
| 44 | 343 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001016 | Obat bisa difoto sebagian | http://terminology.kemkes.go.id/sp |
| 45 | 344 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001017 | Obat disimpan oleh anggota keluarga lain | http://terminology.kemkes.go.id/sp |
| 46 | 345 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001018 | Obat hilang | http://terminology.kemkes.go.id/sp |
| 47 | 346 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001019 | Obat habis | http://terminology.kemkes.go.id/sp |
| 48 | 347 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001020 | Lupa menyimpan dimana | http://terminology.kemkes.go.id/sp |
| 49 | 364 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001023 | Pasien dirujuk ke Rumah Sakit | http://terminology.kemkes.go.id/sp |
| 50 | 365 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001024 | Berobat di Puskesmas (tidak pernah rujuk) | http://terminology.kemkes.go.id/sp |
| 51 | 366 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001025 | Periksa di klinik mandiri | http://terminology.kemkes.go.id/sp |
| 52 | 367 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001026 | Rujuk balik ke Puskesmas dari RS (PRB) | http://terminology.kemkes.go.id/sp |
| 53 | 379 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001027 | Surat rujukan hilang | http://terminology.kemkes.go.id/sp |
| 54 | 380 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001028 | Surat rujukan disimpan oleh anggota keluarga | http://terminology.kemkes.go.id/sp |
| 55 | 381 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP000407 | Privasi | http://terminology.kemkes.go.id/sp |
| 56 | 391 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001015 | Obat bisa difoto seluruhnya | http://terminology.kemkes.go.id/sp |
| 57 | 392 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001016 | Obat bisa difoto sebagian | http://terminology.kemkes.go.id/sp |
| 58 | 393 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001017 | Obat disimpan oleh anggota keluarga lain | http://terminology.kemkes.go.id/sp |
| 59 | 394 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001018 | Obat hilang | http://terminology.kemkes.go.id/sp |
| 60 | 395 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001019 | Obat habis | http://terminology.kemkes.go.id/sp |
| 61 | 396 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001020 | Lupa menyimpan dimana | http://terminology.kemkes.go.id/sp |
| 62 | 399 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001029 | Beli obat sendiri | http://terminology.kemkes.go.id/sp |
| 63 | 400 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001030 | Punya obat di rumah | http://terminology.kemkes.go.id/sp |
| 64 | 401 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001031 | Obat tidak tersedia di RS | http://terminology.kemkes.go.id/sp |
| 65 | 402 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001032 | Mengambil obat di apotek luar RS | http://terminology.kemkes.go.id/sp |
| 66 | 403 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001033 | Terapi belum membutuhkan obat | http://terminology.kemkes.go.id/sp |
| 67 | 404 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001034 | Obat dihentikan | http://terminology.kemkes.go.id/sp |
| 68 | 405 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001035 | Obat diganti | http://terminology.kemkes.go.id/sp |
| 69 | 406 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001036 | Sengaja tidak mengambil obat | http://terminology.kemkes.go.id/sp |
| 70 | 407 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001037 | Kendala administrasi | http://terminology.kemkes.go.id/sp |
| 71 | 408 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001038 | Tidak tahu | http://terminology.kemkes.go.id/sp |
| 72 | 423 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001015 | Obat bisa difoto seluruhnya | http://terminology.kemkes.go.id/sp |
| 73 | 424 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001016 | Obat bisa difoto sebagian | http://terminology.kemkes.go.id/sp |
| 74 | 425 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001017 | Obat disimpan oleh anggota keluarga lain | http://terminology.kemkes.go.id/sp |
| 75 | 426 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001018 | Obat hilang | http://terminology.kemkes.go.id/sp |
| 76 | 427 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001019 | Obat habis | http://terminology.kemkes.go.id/sp |
| 77 | 428 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001020 | Lupa menyimpan dimana | http://terminology.kemkes.go.id/sp |
| 78 | 431 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001029 | Beli obat sendiri | http://terminology.kemkes.go.id/sp |
| 79 | 432 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001030 | Punya obat di rumah | http://terminology.kemkes.go.id/sp |
| 80 | 433 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001031 | Obat tidak tersedia di RS | http://terminology.kemkes.go.id/sp |
| 81 | 434 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001032 | Mengambil obat di apotek luar RS | http://terminology.kemkes.go.id/sp |
| 82 | 435 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001033 | Terapi belum membutuhkan obat | http://terminology.kemkes.go.id/sp |
| 83 | 436 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001034 | Obat dihentikan | http://terminology.kemkes.go.id/sp |
| 84 | 437 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001035 | Obat diganti | http://terminology.kemkes.go.id/sp |
| 85 | 438 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001036 | Sengaja tidak mengambil obat | http://terminology.kemkes.go.id/sp |
| 86 | 439 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001037 | Kendala administrasi | http://terminology.kemkes.go.id/sp |
| 87 | 440 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001038 | Tidak tahu | http://terminology.kemkes.go.id/sp |
| 88 | 455 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001015 | Obat bisa difoto seluruhnya | http://terminology.kemkes.go.id/sp |
| 89 | 456 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001016 | Obat bisa difoto sebagian | http://terminology.kemkes.go.id/sp |
| 90 | 457 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001017 | Obat disimpan oleh anggota keluarga lain | http://terminology.kemkes.go.id/sp |
| 91 | 458 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001018 | Obat hilang | http://terminology.kemkes.go.id/sp |
| 92 | 459 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001019 | Obat habis | http://terminology.kemkes.go.id/sp |
| 93 | 460 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001020 | Lupa menyimpan dimana | http://terminology.kemkes.go.id/sp |
| 94 | 463 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001029 | Beli obat sendiri | http://terminology.kemkes.go.id/sp |
| 95 | 464 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001030 | Punya obat di rumah | http://terminology.kemkes.go.id/sp |
| 96 | 465 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001031 | Obat tidak tersedia di RS | http://terminology.kemkes.go.id/sp |
| 97 | 466 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001032 | Mengambil obat di apotek luar RS | http://terminology.kemkes.go.id/sp |
| 98 | 467 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001033 | Terapi belum membutuhkan obat | http://terminology.kemkes.go.id/sp |
| 99 | 468 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001034 | Obat dihentikan | http://terminology.kemkes.go.id/sp |
| 100 | 469 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001035 | Obat diganti | http://terminology.kemkes.go.id/sp |
| 101 | 470 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001036 | Sengaja tidak mengambil obat | http://terminology.kemkes.go.id/sp |
| 102 | 471 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001037 | Kendala administrasi | http://terminology.kemkes.go.id/sp |
| 103 | 472 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001038 | Tidak tahu | http://terminology.kemkes.go.id/sp |
| 104 | 487 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001027 | Surat rujukan hilang | http://terminology.kemkes.go.id/sp |
| 105 | 488 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001028 | Surat rujukan disimpan oleh anggota keluarga | http://terminology.kemkes.go.id/sp |
| 106 | 489 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP000407 | Privasi | http://terminology.kemkes.go.id/sp |
| 107 | 495 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001039 | Seluruh obat dari Puskesmas | http://terminology.kemkes.go.id/sp |
| 108 | 496 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001040 | Sebagian obat dari Puskesmas, sebagian apotek luar | http://terminology.kemkes.go.id/sp |
| 109 | 497 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001041 | Seluruh obat dari apotek luar | http://terminology.kemkes.go.id/sp |
| 110 | 498 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001042 | Tidak mendapat obat | http://terminology.kemkes.go.id/sp |
| 111 | 501 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001015 | Obat bisa difoto seluruhnya | http://terminology.kemkes.go.id/sp |
| 112 | 502 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001016 | Obat bisa difoto sebagian | http://terminology.kemkes.go.id/sp |
| 113 | 503 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001017 | Obat disimpan oleh anggota keluarga lain | http://terminology.kemkes.go.id/sp |
| 114 | 504 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001018 | Obat hilang | http://terminology.kemkes.go.id/sp |
| 115 | 505 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001019 | Obat habis | http://terminology.kemkes.go.id/sp |
| 116 | 506 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001020 | Lupa menyimpan dimana | http://terminology.kemkes.go.id/sp |
| 117 | 509 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001029 | Beli obat sendiri | http://terminology.kemkes.go.id/sp |
| 118 | 510 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001030 | Punya obat di rumah | http://terminology.kemkes.go.id/sp |
| 119 | 511 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001031 | Obat tidak tersedia di RS | http://terminology.kemkes.go.id/sp |
| 120 | 512 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001032 | Mengambil obat di apotek luar RS | http://terminology.kemkes.go.id/sp |
| 121 | 513 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001033 | Terapi belum membutuhkan obat | http://terminology.kemkes.go.id/sp |
| 122 | 514 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001034 | Obat dihentikan | http://terminology.kemkes.go.id/sp |
| 123 | 515 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001035 | Obat diganti | http://terminology.kemkes.go.id/sp |
| 124 | 516 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001036 | Sengaja tidak mengambil obat | http://terminology.kemkes.go.id/sp |
| 125 | 517 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001037 | Kendala administrasi | http://terminology.kemkes.go.id/sp |
| 126 | 518 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001038 | Tidak tahu | http://terminology.kemkes.go.id/sp |
| 127 | 535 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001043 | Metformin | http://terminology.kemkes.go.id/sp |
| 128 | 536 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001044 | Glimepiride | http://terminology.kemkes.go.id/sp |
| 129 | 537 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001045 | Injeksi Insulin | http://terminology.kemkes.go.id/sp |
| 130 | 538 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001046 | Amlodipine | http://terminology.kemkes.go.id/sp |
| 131 | 539 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001047 | Captopril | http://terminology.kemkes.go.id/sp |
| 132 | 540 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001048 | Cadesartan | http://terminology.kemkes.go.id/sp |
| 133 | 541 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001049 | Bisoprolol | http://terminology.kemkes.go.id/sp |
| 134 | 542 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001050 | Spironolakton | http://terminology.kemkes.go.id/sp |
| 135 | 547 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001051 | 500 mg | http://terminology.kemkes.go.id/sp |
| 136 | 548 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001052 | 850 mg | http://terminology.kemkes.go.id/sp |
| 137 | 557 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001053 | 0.5 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 138 | 558 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001054 | 1 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 139 | 559 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001055 | 1.5 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 140 | 560 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001056 | 2 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 141 | 561 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001057 | 0.5 tablet 2 kali sehari | http://terminology.kemkes.go.id/sp |
| 142 | 562 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001058 | 1 tablet 2 kali sehari | http://terminology.kemkes.go.id/sp |
| 143 | 563 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001059 | 1.5 tablet 2 kali | http://terminology.kemkes.go.id/sp |
| 144 | 564 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001060 | 2 tablet 2 kali sehari | http://terminology.kemkes.go.id/sp |
| 145 | 565 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001061 | 0.5 tablet 3 kali | http://terminology.kemkes.go.id/sp |
| 146 | 566 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001062 | 1 tablet 3 kali sehari | http://terminology.kemkes.go.id/sp |
| 147 | 567 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001063 | 1.5 tablet 3 kali sehari | http://terminology.kemkes.go.id/sp |
| 148 | 568 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001064 | 2 tablet 3 kali sehari | http://terminology.kemkes.go.id/sp |
| 149 | 582 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001065 | 1 mg | http://terminology.kemkes.go.id/sp |
| 150 | 583 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001066 | 2 mg | http://terminology.kemkes.go.id/sp |
| 151 | 584 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001067 | 3 mg | http://terminology.kemkes.go.id/sp |
| 152 | 585 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001068 | 4 mg | http://terminology.kemkes.go.id/sp |
| 153 | 594 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001053 | 0.5 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 154 | 595 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001054 | 1 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 155 | 596 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001055 | 1.5 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 156 | 597 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001056 | 2 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 157 | 598 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001057 | 0.5 tablet 2 kali sehari | http://terminology.kemkes.go.id/sp |
| 158 | 599 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001058 | 1 tablet 2 kali sehari | http://terminology.kemkes.go.id/sp |
| 159 | 600 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001059 | 1.5 tablet 2 kali | http://terminology.kemkes.go.id/sp |
| 160 | 601 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001060 | 2 tablet 2 kali sehari | http://terminology.kemkes.go.id/sp |
| 161 | 602 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001061 | 0.5 tablet 3 kali | http://terminology.kemkes.go.id/sp |
| 162 | 603 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001062 | 1 tablet 3 kali sehari | http://terminology.kemkes.go.id/sp |
| 163 | 604 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001063 | 1.5 tablet 3 kali sehari | http://terminology.kemkes.go.id/sp |
| 164 | 605 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001064 | 2 tablet 3 kali sehari | http://terminology.kemkes.go.id/sp |
| 165 | 619 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001069 | 100 unit/mL, 3 mL | http://terminology.kemkes.go.id/sp |
| 166 | 628 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001070 | 1 kali suntik | http://terminology.kemkes.go.id/sp |
| 167 | 629 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001071 | 2 kali suntik | http://terminology.kemkes.go.id/sp |
| 168 | 630 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001072 | 3 kali suntik | http://terminology.kemkes.go.id/sp |
| 169 | 631 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001073 | 4 kali suntik | http://terminology.kemkes.go.id/sp |
| 170 | 632 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001074 | 5 kali suntik | http://terminology.kemkes.go.id/sp |
| 171 | 633 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001075 | 6 kali suntik | http://terminology.kemkes.go.id/sp |
| 172 | 644 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001076 | 5 mg | http://terminology.kemkes.go.id/sp |
| 173 | 645 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001077 | 10 mg | http://terminology.kemkes.go.id/sp |
| 174 | 654 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001053 | 0.5 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 175 | 655 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001054 | 1 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 176 | 656 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001055 | 1.5 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 177 | 657 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001056 | 2 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 178 | 658 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001057 | 0.5 tablet 2 kali sehari | http://terminology.kemkes.go.id/sp |
| 179 | 659 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001058 | 1 tablet 2 kali sehari | http://terminology.kemkes.go.id/sp |
| 180 | 660 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001059 | 1.5 tablet 2 kali | http://terminology.kemkes.go.id/sp |
| 181 | 661 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001060 | 2 tablet 2 kali sehari | http://terminology.kemkes.go.id/sp |
| 182 | 662 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001061 | 0.5 tablet 3 kali | http://terminology.kemkes.go.id/sp |
| 183 | 663 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001062 | 1 tablet 3 kali sehari | http://terminology.kemkes.go.id/sp |
| 184 | 664 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001063 | 1.5 tablet 3 kali sehari | http://terminology.kemkes.go.id/sp |
| 185 | 665 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001064 | 2 tablet 3 kali sehari | http://terminology.kemkes.go.id/sp |
| 186 | 679 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001078 | 12.5 mg | http://terminology.kemkes.go.id/sp |
| 187 | 680 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001079 | 25 mg | http://terminology.kemkes.go.id/sp |
| 188 | 681 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001080 | 50 mg | http://terminology.kemkes.go.id/sp |
| 189 | 690 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001053 | 0.5 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 190 | 691 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001054 | 1 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 191 | 692 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001055 | 1.5 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 192 | 693 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001056 | 2 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 193 | 694 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001057 | 0.5 tablet 2 kali sehari | http://terminology.kemkes.go.id/sp |
| 194 | 695 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001058 | 1 tablet 2 kali sehari | http://terminology.kemkes.go.id/sp |
| 195 | 696 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001059 | 1.5 tablet 2 kali | http://terminology.kemkes.go.id/sp |
| 196 | 697 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001060 | 2 tablet 2 kali sehari | http://terminology.kemkes.go.id/sp |
| 197 | 698 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001061 | 0.5 tablet 3 kali | http://terminology.kemkes.go.id/sp |
| 198 | 699 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001062 | 1 tablet 3 kali sehari | http://terminology.kemkes.go.id/sp |
| 199 | 700 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001063 | 1.5 tablet 3 kali sehari | http://terminology.kemkes.go.id/sp |
| 200 | 701 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001064 | 2 tablet 3 kali sehari | http://terminology.kemkes.go.id/sp |
| 201 | 715 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001068 | 4 mg | http://terminology.kemkes.go.id/sp |
| 202 | 716 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001081 | 8 mg | http://terminology.kemkes.go.id/sp |
| 203 | 717 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001082 | 16 mg | http://terminology.kemkes.go.id/sp |
| 204 | 718 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001083 | 32 mg | http://terminology.kemkes.go.id/sp |
| 205 | 727 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001053 | 0.5 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 206 | 728 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001054 | 1 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 207 | 729 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001055 | 1.5 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 208 | 730 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001056 | 2 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 209 | 731 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001057 | 0.5 tablet 2 kali sehari | http://terminology.kemkes.go.id/sp |
| 210 | 732 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001058 | 1 tablet 2 kali sehari | http://terminology.kemkes.go.id/sp |
| 211 | 733 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001059 | 1.5 tablet 2 kali | http://terminology.kemkes.go.id/sp |
| 212 | 734 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001060 | 2 tablet 2 kali sehari | http://terminology.kemkes.go.id/sp |
| 213 | 735 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001061 | 0.5 tablet 3 kali | http://terminology.kemkes.go.id/sp |
| 214 | 736 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001062 | 1 tablet 3 kali sehari | http://terminology.kemkes.go.id/sp |
| 215 | 737 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001063 | 1.5 tablet 3 kali sehari | http://terminology.kemkes.go.id/sp |
| 216 | 738 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001064 | 2 tablet 3 kali sehari | http://terminology.kemkes.go.id/sp |
| 217 | 752 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001084 | 2.5 mg | http://terminology.kemkes.go.id/sp |
| 218 | 753 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001076 | 5 mg | http://terminology.kemkes.go.id/sp |
| 219 | 754 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001077 | 10 mg | http://terminology.kemkes.go.id/sp |
| 220 | 763 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001053 | 0.5 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 221 | 764 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001054 | 1 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 222 | 765 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001055 | 1.5 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 223 | 766 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001056 | 2 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 224 | 767 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001057 | 0.5 tablet 2 kali sehari | http://terminology.kemkes.go.id/sp |
| 225 | 768 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001058 | 1 tablet 2 kali sehari | http://terminology.kemkes.go.id/sp |
| 226 | 769 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001059 | 1.5 tablet 2 kali | http://terminology.kemkes.go.id/sp |
| 227 | 770 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001060 | 2 tablet 2 kali sehari | http://terminology.kemkes.go.id/sp |
| 228 | 771 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001061 | 0.5 tablet 3 kali | http://terminology.kemkes.go.id/sp |
| 229 | 772 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001062 | 1 tablet 3 kali sehari | http://terminology.kemkes.go.id/sp |
| 230 | 773 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001063 | 1.5 tablet 3 kali sehari | http://terminology.kemkes.go.id/sp |
| 231 | 774 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001064 | 2 tablet 3 kali sehari | http://terminology.kemkes.go.id/sp |
| 232 | 788 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001079 | 25 mg | http://terminology.kemkes.go.id/sp |
| 233 | 789 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001080 | 50 mg | http://terminology.kemkes.go.id/sp |
| 234 | 790 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001085 | 100 mg | http://terminology.kemkes.go.id/sp |
| 235 | 799 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001053 | 0.5 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 236 | 800 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001054 | 1 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 237 | 801 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001055 | 1.5 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 238 | 802 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001056 | 2 tablet 1 kali sehari | http://terminology.kemkes.go.id/sp |
| 239 | 803 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001057 | 0.5 tablet 2 kali sehari | http://terminology.kemkes.go.id/sp |
| 240 | 804 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001058 | 1 tablet 2 kali sehari | http://terminology.kemkes.go.id/sp |
| 241 | 805 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001059 | 1.5 tablet 2 kali | http://terminology.kemkes.go.id/sp |
| 242 | 806 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001060 | 2 tablet 2 kali sehari | http://terminology.kemkes.go.id/sp |
| 243 | 807 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001061 | 0.5 tablet 3 kali | http://terminology.kemkes.go.id/sp |
| 244 | 808 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001062 | 1 tablet 3 kali sehari | http://terminology.kemkes.go.id/sp |
| 245 | 809 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001063 | 1.5 tablet 3 kali sehari | http://terminology.kemkes.go.id/sp |
| 246 | 810 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.item.item.answer.valueCoding` | SP001064 | 2 tablet 3 kali sehari | http://terminology.kemkes.go.id/sp |
| 247 | 833 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001086 | Bisa | http://terminology.kemkes.go.id/sp |
| 248 | 834 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001087 | Tidak, responden stroke | http://terminology.kemkes.go.id/sp |
| 249 | 835 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001088 | Tidak, responden lansia | http://terminology.kemkes.go.id/sp |
| 250 | 836 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001089 | Tidak, responden memiliki gangguan penglihatan | http://terminology.kemkes.go.id/sp |
| 251 | 837 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001090 | Tidak, respondedn ODGJ | http://terminology.kemkes.go.id/sp |
| 252 | 838 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001091 | Tidak, responden memiliki gangguan kognitif (contoh: Demensia) | http://terminology.kemkes.go.id/sp |
| 253 | 844 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001092 | Responden paham | http://terminology.kemkes.go.id/sp |
| 254 | 845 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001093 | Responden memiliki pertanyaan lanjutan | http://terminology.kemkes.go.id/sp |
| 255 | 848 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001092 | Responden paham | http://terminology.kemkes.go.id/sp |
| 256 | 849 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001093 | Responden memiliki pertanyaan lanjutan | http://terminology.kemkes.go.id/sp |
| 257 | 852 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | 102 | Pusat Kesehatan Masyarakat | http://terminology.kemkes.go.id/CodeSystem/organization-type |
| 258 | 853 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | 103 | Klinik | http://terminology.kemkes.go.id/CodeSystem/organization-type |
| 259 | 854 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | 101 | Praktek mandiri | http://terminology.kemkes.go.id/CodeSystem/organization-type |
| 260 | 855 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | 104 | Rumah Sakit | http://terminology.kemkes.go.id/CodeSystem/organization-type |

### Code per CodeSystem

| CodeSystem | Jumlah |
|---|---|
| http://terminology.kemkes.go.id/sp | 238 |
| http://terminology.kemkes.go.id/CodeSystem/organization-type | 7 |
| http://loinc.org | 5 |
| http://snomed.info/sct | 4 |
| https://fhir.kemkes.go.id/r4/StructureDefinition/administrativeCode | 4 |
| http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl | 1 |
| http://terminology.hl7.org/CodeSystem/data-absent-reason | 1 |
| **Total** | **260** |

## Variabel di luar payload

Semua variabel BQ harus masuk ke salah satu payload. Baris dengan variabel BQ di sini = ⚠️ perlu dicek.

| Baris | Variabel BQ | Variabel dictionary | Resource | Path |
|---|---|---|---|---|
| – | – | – | – | – |
