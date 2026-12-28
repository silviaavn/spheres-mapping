# Output Form: SIGA Pelayanan KB

Sumber: `mapping/phdt-data-dictionary-siga-pelayanan-kb.csv`
Dibuat otomatis oleh `scripts/form_output.py` dari kolom `jumlah instance` dan `jumlah code`.
Kolom **Baris** = nomor baris di file CSV sumber, untuk ditelusuri.

File terkait: [`output.md`](../output.md) (konsolidasi semua form) · [`frekuensi-payload.md`](../frekuensi-payload.md) · [`frekuensi-code.md`](../frekuensi-code.md) · [dictionary](../mapping/phdt-data-dictionary-siga-pelayanan-kb.csv)

## Ringkasan

| Item | Jumlah |
|---|---|
| Payload (`jumlah instance` = 1) | 16 |
| Code (`jumlah code` = 1) | 30 |
| Code unik (code + CodeSystem) | 30 |
| Code SP (`http://terminology.kemkes.go.id/sp`) | 12 |
| Variabel BQ (unik) | 25 |
| Variabel raw (variabel dictionary; belum ada file mentah) | 25 |

## Payload

| # | Baris | Resource | Code pembeda | Display | Variabel BQ → Path (baris) |
|---|---|---|---|---|---|
| 1 | 2–17 | Patient | – | – | `nik_istri` → `Patient.identifier.value` (2)<br>`nama_istri` → `Patient.name.text` (5)<br>`tanggal_lahir_istri` → `Patient.birthDate` (8)<br>`no_handphone` → `Patient.telecom.value` (9)<br>`alamat` → `Patient.address.line` (12)<br>`nama_suami` → `Patient.contact.name.text` (15) |
| 2 | 18–40 | Encounter | – | – | `tanggal_pelayanan` → `Encounter.period.start` (19)<br>`tanggal_pelayanan` → `Encounter.period.end` (20)<br>`tanggal_pelayanan` → `Encounter.statusHistory.period.start` (22)<br>`tanggal_pelayanan` → `Encounter.statusHistory.period.end` (23)<br>`tanggal_pelayanan` → `Encounter.statusHistory.period.start` (25)<br>`tanggal_pelayanan` → `Encounter.statusHistory.period.end` (26)<br>`tanggal_pelayanan` → `Encounter.statusHistory.period.start` (28)<br>`tanggal_pelayanan` → `Encounter.statusHistory.period.end` (29)<br>`pelayanan_bergerak` → `Encounter.class` (30)<br>`pelayanan_bergerak` → `Encounter.class` (31)<br>`nama_istri` → `Encounter.subject.display` (33)<br>`nama_fasyankes_jejaring` → `Encounter.serviceProvider.reference` (37) |
| 3 | 41–47 | Condition | Z30.9 | Contraceptive management, unspecified | `tanggal_pelayanan` → `Condition.recordedDate` (46)<br>`tanggal_pelayanan` → `Condition.onsetDateTime` (47) |
| 4 | 48–60 | Observation | status-peserta-kb | Status peserta KB | `status_peserta_kb` → `Observation.status` (48)<br>`status_peserta_kb` → `Observation.valueCodeableConcept.coding` (51)<br>`status_peserta_kb` → `Observation.valueCodeableConcept.coding` (52)<br>`status_peserta_kb` → `Observation.valueCodeableConcept.coding` (53)<br>`status_peserta_kb` → `Observation.valueCodeableConcept.coding` (54)<br>`nama_istri` → `Observation.subject.display` (56)<br>`tanggal_pelayanan` → `Observation.effectiveDateTime` (58)<br>`ingestion_timestamp` → `Observation.issued` (59) |
| 5 | 61–69 | Consent | – | – | `informed_choice_consent` → `Consent.category.coding` (61)<br>`informed_choice_consent` → `Consent.status` (62)<br>`nama_istri` → `Consent.patient.reference` (64)<br>`tanggal_pelayanan` → `Consent.dateTime` (65) |
| 6 | 70–76 | Condition | 255410009 | Maternal postpartum | `pasca_persalinan` → `Condition.clinicalStatus.coding` (70)<br>`nama_istri` → `Condition.subject.reference` (73)<br>`tanggal_pelayanan` → `Condition.onsetDateTime` (75)<br>`ingestion_timestamp` → `Condition.recordedDate` (76) |
| 7 | 77–83 | Condition | 17369002 | Miscarriage | `pasca_keguguran` → `Condition.clinicalStatus.coding` (77)<br>`nama_istri` → `Condition.subject.reference` (80)<br>`tanggal_pelayanan` → `Condition.onsetDateTime` (82)<br>`ingestion_timestamp` → `Condition.recordedDate` (83) |
| 8 | 84–86 | Observation | 8659-5 | Birth control method - Reported | `tindakan_operatif_pemberian_pemasangan` → `Observation.code.coding` (86) |
| 9 | 87–87 | Observation | 86651-7 | Birth control method at exit Reported --at exit | `tindakan_pencabutan_pemasangan` → `Observation.code.coding` (87) |
| 10 | 88–106 | Observation | 128538000 | Removal of device | `tindakan_pencabutan` → `Observation.valueCodeableConcept.coding` (89)<br>`nama_istri` → `Observation.subject.display` (102)<br>`tanggal_pelayanan` → `Observation.effectiveDateTime` (104)<br>`ingestion_timestamp` → `Observation.issued` (105) |
| 11 | 107–113 | Condition | 1279829008 | Disorder due to contraceptive use | `kasus_komplikasi_berat` → `Condition.clinicalStatus.coding` (107)<br>`nama_istri` → `Condition.subject.reference` (110)<br>`tanggal_pelayanan` → `Condition.onsetDateTime` (112)<br>`ingestion_timestamp` → `Condition.recordedDate` (113) |
| 12 | 114–120 | Condition | 102955006 | Contraception failure | `kasus_kegagalan` → `Condition.clinicalStatus.coding` (114)<br>`nama_istri` → `Condition.subject.reference` (117)<br>`tanggal_pelayanan` → `Condition.onsetDateTime` (119)<br>`ingestion_timestamp` → `Condition.recordedDate` (120) |
| 13 | 121–124 | Coverage | – | – | `asuransi_bpjs` → `Coverage.beneficiary.reference` (121)<br>`asuransi_bpjs` → `Coverage.type.coding` (124) |
| 14 | 125–128 | Coverage | – | – | `asuransi_lainnya` → `Coverage.beneficiary.reference` (125)<br>`asuransi_lainnya` → `Coverage.type.coding` (128) |
| 15 | 129–132 | Coverage | – | – | `asuransi_tidak` → `Coverage.beneficiary.reference` (129)<br>`asuransi_tidak` → `Coverage.type.coding` (132) |
| 16 | 133–144 | Observation | SP001176 | Sumber Alokon | `sumber_alokon_apbn` → `Observation.valueCodeableConcept.coding` (136)<br>`sumber_alokon_apbd` → `Observation.valueCodeableConcept.coding` (137)<br>`sumber_alokon_mandiri` → `Observation.valueCodeableConcept.coding` (138)<br>`nama_istri` → `Observation.subject.display` (140)<br>`tanggal_pelayanan` → `Observation.effectiveDateTime` (142)<br>`ingestion_timestamp` → `Observation.issued` (143) |

### Payload per resource

| Resource | Jumlah |
|---|---|
| Condition | 5 |
| Observation | 5 |
| Coverage | 3 |
| Patient | 1 |
| Encounter | 1 |
| Consent | 1 |
| **Total** | **16** |

## Code

| # | Baris | Resource | Path | Code | Display | CodeSystem |
|---|---|---|---|---|---|---|
| 1 | 43 | Condition | `Condition.code.coding` | Z30.9 | Contraceptive management, unspecified | http://hl7.org/fhir/sid/icd-10 |
| 2 | 50 | Observation | `Observation.code.coding` | status-peserta-kb | Status peserta KB | https://fhir.kemkes.go.id/id/siga |
| 3 | 51 | Observation | `Observation.valueCodeableConcept.coding` | SP001166 | Peserta KB Baru | http://terminology.kemkes.go.id/sp |
| 4 | 52 | Observation | `Observation.valueCodeableConcept.coding` | SP001167 | Peserta KB Ganti Cara | http://terminology.kemkes.go.id/sp |
| 5 | 53 | Observation | `Observation.valueCodeableConcept.coding` | SP001168 | Peserta KB Ulangan | http://terminology.kemkes.go.id/sp |
| 6 | 54 | Observation | `Observation.valueCodeableConcept.coding` | SP001169 | Komplikasi Berat/Kegagalan/Pencabutan | http://terminology.kemkes.go.id/sp |
| 7 | 72 | Condition | `Condition.code.coding` | 255410009 | Maternal postpartum | http://snomed.info/sct |
| 8 | 79 | Condition | `Condition.code.coding` | 17369002 | Miscarriage | http://snomed.info/sct |
| 9 | 86 | Observation | `Observation.code.coding` | 8659-5 | Birth control method - Reported | http://loinc.org |
| 10 | 87 | Observation | `Observation.code.coding` | 86651-7 | Birth control method at exit Reported --at exit | http://loinc.org |
| 11 | 88 | Observation | `Observation.code.coding` | 128538000 | Removal of device | http://snomed.info/sct |
| 12 | 89 | Observation | `Observation.valueCodeableConcept.coding` | SP001170 | Suntikan 1 Bulanan | http://terminology.kemkes.go.id/sp |
| 13 | 90 | Observation | `Observation.valueCodeableConcept.coding` | SP001171 | Suntikan 3 Bulanan Kombinasi | http://terminology.kemkes.go.id/sp |
| 14 | 91 | Observation | `Observation.valueCodeableConcept.coding` | SP001172 | Suntikan 3 Bulanan Progestin | http://terminology.kemkes.go.id/sp |
| 15 | 92 | Observation | `Observation.valueCodeableConcept.coding` | LA27908-5 | Combined oral contraceptive pills | http://loinc.org |
| 16 | 93 | Observation | `Observation.valueCodeableConcept.coding` | LA27909-3 | Progestin only contraceptive pills | http://loinc.org |
| 17 | 94 | Observation | `Observation.valueCodeableConcept.coding` | LA6523-0 | Condom | http://loinc.org |
| 18 | 95 | Observation | `Observation.valueCodeableConcept.coding` | 438455008 | Implantation of etonogestrel implant | http://snomed.info/sct |
| 19 | 96 | Observation | `Observation.valueCodeableConcept.coding` | 428516004 | Implantation of progestogen implant | http://snomed.info/sct |
| 20 | 97 | Observation | `Observation.valueCodeableConcept.coding` | LA6527-1 | Intrauterine device | http://loinc.org |
| 21 | 98 | Observation | `Observation.valueCodeableConcept.coding` | 22523008 | Vasectomy | http://snomed.info/sct |
| 22 | 99 | Observation | `Observation.valueCodeableConcept.coding` | 77543007 | Ligation of fallopian tube | http://snomed.info/sct |
| 23 | 100 | Observation | `Observation.valueCodeableConcept.coding` | SP001173 | IUD Post Partum | http://terminology.kemkes.go.id/sp |
| 24 | 109 | Condition | `Condition.code.coding` | 1279829008 | Disorder due to contraceptive use | http://snomed.info/sct |
| 25 | 116 | Condition | `Condition.code.coding` | 102955006 | Contraception failure | http://snomed.info/sct |
| 26 | 128 | Coverage | `Coverage.type.coding` | SP001174 | Asuransi lainnya | http://terminology.kemkes.go.id/sp |
| 27 | 135 | Observation | `Observation.code.coding` | SP001176 | Sumber Alokon | http://terminology.kemkes.go.id/sp |
| 28 | 136 | Observation | `Observation.valueCodeableConcept.coding` | SP001177 | APBN | http://terminology.kemkes.go.id/sp |
| 29 | 137 | Observation | `Observation.valueCodeableConcept.coding` | SP000042 | APBD | http://terminology.kemkes.go.id/sp |
| 30 | 138 | Observation | `Observation.valueCodeableConcept.coding` | LA6369-8 | Self-pay | http://loinc.org |

### Code per CodeSystem

| CodeSystem | Jumlah |
|---|---|
| http://terminology.kemkes.go.id/sp | 12 |
| http://snomed.info/sct | 9 |
| http://loinc.org | 7 |
| http://hl7.org/fhir/sid/icd-10 | 1 |
| https://fhir.kemkes.go.id/id/siga | 1 |
| **Total** | **30** |

## Variabel di luar payload

Semua variabel BQ harus masuk ke salah satu payload. Baris dengan variabel BQ di sini = ⚠️ perlu dicek.

| Baris | Variabel BQ | Variabel dictionary | Resource | Path |
|---|---|---|---|---|
| – | – | – | – | – |
