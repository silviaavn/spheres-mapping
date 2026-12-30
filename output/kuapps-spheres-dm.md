# Output Form: Kuapps Spheres - DM

Sumber: `mapping/phdt-data-dictionary-kuapps-spheres-dm.csv`
Dibuat otomatis oleh `scripts/form_output.py` dari kolom `jumlah instance` dan `jumlah code`.
Kolom **Baris** = nomor baris di file CSV sumber, untuk ditelusuri.

File terkait: [`output.md`](../output.md) (konsolidasi semua form) · [`frekuensi-payload.md`](../frekuensi-payload.md) · [`frekuensi-code.md`](../frekuensi-code.md) · [dictionary](../mapping/phdt-data-dictionary-kuapps-spheres-dm.csv)

## Ringkasan

| Item | Jumlah |
|---|---|
| Payload (`jumlah instance` = 1) | 10 |
| Code (`jumlah code` = 1) | 35 |
| Code unik (code + CodeSystem) | 33 |
| Code SP (`http://terminology.kemkes.go.id/sp`) | 16 |
| Variabel BQ (unik) | 0 |
| Variabel raw (variabel dictionary; belum ada file mentah) | 27 |

## Payload

| # | Baris | Resource | Code pembeda | Display | Variabel BQ → Path (baris) |
|---|---|---|---|---|---|
| 1 | 2–35 | Encounter | – | – | _TaskID_ → `Encounter.identifier.value` (2, tanpa BQ)<br>_Tanggal Kunjungan_ → `Encounter.period.start` (10, tanpa BQ)<br>_Puskesmas Pengampu_ → `Encounter.serviceProvider.display` (22, tanpa BQ)<br>_Desa Ampuan_ → `Encounter.location.location.display` (25, tanpa BQ)<br>_Posyandu Ampuan_ → `Encounter.location.location.display` (26, tanpa BQ)<br>_Jenis Kunjungan_ → `Encounter.extension.valueCode` (28, tanpa BQ)<br>_Jenis Tugas_ → `Encounter.reasonCode.coding` (30, tanpa BQ) |
| 2 | 36–43 | Condition | 390906007 | Follow-up encounter | – |
| 3 | 44–55 | Observation | SP001154 | Status Pelaksanaan Kunjungan Rumah | _Apakah kunjungan rumah bisa dilakukan?_ → `Observation.valueCodeableConcept.coding` (46, tanpa BQ) |
| 4 | 56–64 | Consent | SP001123 | Intervensi SPHERES | _Saya telah memperoleh persetujuan dari responden dan/atau anggota keluarga responden untuk mengumpulkan informasi pribadi dan kesehatan, serta mengambil gambar atau foto bersama responden dan/atau rumah responden guna keperluan penyelesaian tugas. Seluruh informasi dan dokumentasi yang dikumpulkan akan digunakan secara bertanggung jawab dan sebaik-baiknya untuk mendukung kepentingan kesehatan masyarakat. Responden dan/atau anggota keluarga responden telah memberikan persetujuan atas pengumpulan informasi dan dokumentasi tersebut._ → `Consent.provision.provision[0].type` (64, tanpa BQ) |
| 5 | 65–75 | Observation | 418138009 | Patient condition finding | _Kondisi Responden_ → `Observation.valueCodeableConcept.coding` (67, tanpa BQ) |
| 6 | 76–94 | Observation | SP001004 | Pindah keluar kabupaten | _Apakah mengetahui alamat baru?_ → `Observation.valueCodeableConcept.coding` (78, tanpa BQ)<br>_Provinsi_ → `Observation.component.valueCodeableConcept.coding` (82, tanpa BQ)<br>_Kabupaten/Kota_ → `Observation.component.valueCodeableConcept.coding` (84, tanpa BQ)<br>_Kecamatan_ → `Observation.component.valueCodeableConcept.coding` (86, tanpa BQ)<br>_Kelurahan_ → `Observation.component.valueCodeableConcept.coding` (88, tanpa BQ) |
| 7 | 95–103 | Observation | 79378-6 | Cause of death | _Penyebab kematian_ → `Observation.valueString` (97, tanpa BQ)<br>_Tanggal meninggal_ → `Observation.effectiveDateTime` (101, tanpa BQ) |
| 8 | 104–111 | Media | – | – | _Foto Bersama Responden_ → `Media.status` (104, tanpa BQ) |
| 9 | 112–119 | Media | – | – | _Foto Rumah_ → `Media.status` (112, tanpa BQ) |
| 10 | 120–163 | QuestionnaireResponse | https://fhir.kemkes.go.id/sp/Questionnaire/Q00062 | – | _Apakah kondisi responden bisa dijadwalkan untuk ke Puskesmas?_ → `QuestionnaireResponse.item.text` (131, tanpa BQ)<br>_Tanggal rencana pemeriksaan ke faskes_ → `QuestionnaireResponse.item.text` (139, tanpa BQ)<br>_Edukasi responden untuk:- Puasa dari jam 12 malam. Bangun tidur tidak makan dan minum yang berasa dan berwarna. - Berlaku bagi kedua kasus, diagnosis atau treatment gap. Minta responden untuk mengulang instruksi untuk memastikan mereka paham._ → `QuestionnaireResponse.item.text` (142, tanpa BQ)<br>_Edukasi responden bahwa:Hasil pemeriksaan di Puskesmas ada 2 kemungkinan. Sakit & sehat. Jelaskan bahwa diajak ke Puskesmas/faskes untuk memastikan keadaan mereka. Jika hasil bagus (sehat), suspek seharusnya lega dan jangan marah kepada pihak faskes. Minta suspek untuk mengulang instruksi untuk memastikan mereka paham._ → `QuestionnaireResponse.item.text` (146, tanpa BQ)<br>_Faskes tujuan untuk kontrol, pemeriksaan dan/atau pengambilan obat_ → `QuestionnaireResponse.item.text` (150, tanpa BQ)<br>_Puskesmas untuk kontrol, pemeriksaan dan/atau pengambilan obat_ → `QuestionnaireResponse.item.text` (156, tanpa BQ)<br>_Nama Rumah Sakit untuk kontrol, pemeriksaan dan/atau pengambilan obat_ → `QuestionnaireResponse.item.text` (159, tanpa BQ)<br>_Nama Klinik atau Praktik Dokter Mandiri untuk kontrol, pemeriksaan dan/atau pengambilan obat_ → `QuestionnaireResponse.item.text` (162, tanpa BQ) |

### Payload per resource

| Resource | Jumlah |
|---|---|
| Observation | 4 |
| Media | 2 |
| Encounter | 1 |
| Condition | 1 |
| Consent | 1 |
| QuestionnaireResponse | 1 |
| **Total** | **10** |

## Code

| # | Baris | Resource | Path | Code | Display | CodeSystem |
|---|---|---|---|---|---|---|
| 1 | 30 | Encounter | `Encounter.reasonCode.coding` | SP001151 | Diagnosis Gap | http://terminology.kemkes.go.id/sp |
| 2 | 31 | Encounter | `Encounter.reasonCode.coding` | SP001152 | Treatment Gap | http://terminology.kemkes.go.id/sp |
| 3 | 32 | Encounter | `Encounter.reasonCode.coding` | SP001153 | Follow-up Gap | http://terminology.kemkes.go.id/sp |
| 4 | 38 | Condition | `Condition.code.coding` | 390906007 | Follow-up encounter | http://snomed.info/sct |
| 5 | 44 | Observation | `Observation.code.coding` | SP001154 | Status Pelaksanaan Kunjungan Rumah | http://terminology.kemkes.go.id/sp |
| 6 | 46 | Observation | `Observation.valueCodeableConcept.coding` | LA15097-1 | Possible | http://loinc.org |
| 7 | 47 | Observation | `Observation.valueCodeableConcept.coding` | LA4389-8 | Refused | http://loinc.org |
| 8 | 48 | Observation | `Observation.valueCodeableConcept.coding` | LA15185-4 | Unable to complete | http://loinc.org |
| 9 | 49 | Observation | `Observation.valueCodeableConcept.coding` | LA6315-1 | Other than above reasons | http://loinc.org |
| 10 | 56 | Consent | `Consent.category.coding` | SP001123 | Intervensi SPHERES | http://terminology.kemkes.go.id/sp |
| 11 | 65 | Observation | `Observation.code.coding` | 418138009 | Patient condition finding | http://snomed.info/sct |
| 12 | 67 | Observation | `Observation.valueCodeableConcept.coding` | 438949009 | Alive | http://snomed.info/sct |
| 13 | 68 | Observation | `Observation.valueCodeableConcept.coding` | 419099009 | Dead | http://snomed.info/sct |
| 14 | 69 | Observation | `Observation.valueCodeableConcept.coding` | C192586 | Patient Has Moved Away | http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl |
| 15 | 76 | Observation | `Observation.code.coding` | SP001004 | Pindah keluar kabupaten | http://terminology.kemkes.go.id/sp |
| 16 | 80 | Observation | `Observation.dataAbsentReason.coding` | unknown | Unknown | http://terminology.hl7.org/CodeSystem/data-absent-reason |
| 17 | 81 | Observation | `Observation.component.code.coding` | province |  | https://fhir.kemkes.go.id/r4/StructureDefinition/administrativeCode |
| 18 | 83 | Observation | `Observation.component.code.coding` | city |  | https://fhir.kemkes.go.id/r4/StructureDefinition/administrativeCode |
| 19 | 85 | Observation | `Observation.component.code.coding` | district |  | https://fhir.kemkes.go.id/r4/StructureDefinition/administrativeCode |
| 20 | 87 | Observation | `Observation.component.code.coding` | village |  | https://fhir.kemkes.go.id/r4/StructureDefinition/administrativeCode |
| 21 | 95 | Observation | `Observation.code.coding` | 79378-6 | Cause of death | http://loinc.org |
| 22 | 132 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001086 | Bisa | http://terminology.kemkes.go.id/sp |
| 23 | 133 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001087 | Tidak, responden stroke | http://terminology.kemkes.go.id/sp |
| 24 | 134 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001088 | Tidak, responden lansia | http://terminology.kemkes.go.id/sp |
| 25 | 135 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001089 | Tidak, responden memiliki gangguan penglihatan | http://terminology.kemkes.go.id/sp |
| 26 | 136 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001090 | Tidak, respondedn ODGJ | http://terminology.kemkes.go.id/sp |
| 27 | 137 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001091 | Tidak, responden memiliki gangguan kognitif (contoh: Demensia) | http://terminology.kemkes.go.id/sp |
| 28 | 143 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001092 | Responden paham | http://terminology.kemkes.go.id/sp |
| 29 | 144 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001093 | Responden memiliki pertanyaan lanjutan | http://terminology.kemkes.go.id/sp |
| 30 | 147 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001092 | Responden paham | http://terminology.kemkes.go.id/sp |
| 31 | 148 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | SP001093 | Responden memiliki pertanyaan lanjutan | http://terminology.kemkes.go.id/sp |
| 32 | 151 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | 102 | Pusat Kesehatan Masyarakat | http://terminology.kemkes.go.id/CodeSystem/organization-type |
| 33 | 152 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | 103 | Klinik | http://terminology.kemkes.go.id/CodeSystem/organization-type |
| 34 | 153 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | 101 | Praktek mandiri | http://terminology.kemkes.go.id/CodeSystem/organization-type |
| 35 | 154 | QuestionnaireResponse | `QuestionnaireResponse.item.answer.valueCoding` | 104 | Rumah Sakit | http://terminology.kemkes.go.id/CodeSystem/organization-type |

### Code per CodeSystem

| CodeSystem | Jumlah |
|---|---|
| http://terminology.kemkes.go.id/sp | 16 |
| http://loinc.org | 5 |
| http://snomed.info/sct | 4 |
| https://fhir.kemkes.go.id/r4/StructureDefinition/administrativeCode | 4 |
| http://terminology.kemkes.go.id/CodeSystem/organization-type | 4 |
| http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl | 1 |
| http://terminology.hl7.org/CodeSystem/data-absent-reason | 1 |
| **Total** | **35** |

## Variabel di luar payload

Semua variabel BQ harus masuk ke salah satu payload. Baris dengan variabel BQ di sini = ⚠️ perlu dicek.

| Baris | Variabel BQ | Variabel dictionary | Resource | Path |
|---|---|---|---|---|
| – | – | – | – | – |
