# Output Form: SIGA Rekap Keluarga

Sumber: `mapping/phdt-data-dictionary-siga-rekap-keluarga.csv`
Dibuat otomatis oleh `scripts/form_output.py` dari kolom `jumlah instance` dan `jumlah code`.
Kolom **Baris** = nomor baris di file CSV sumber, untuk ditelusuri.

File terkait: [`output.md`](../output.md) (konsolidasi semua form) · [`frekuensi-payload.md`](../frekuensi-payload.md) · [`frekuensi-code.md`](../frekuensi-code.md) · [dictionary](../mapping/phdt-data-dictionary-siga-rekap-keluarga.csv)

## Ringkasan

| Item | Jumlah |
|---|---|
| Payload (`jumlah instance` = 1) | 16 |
| Code (`jumlah code` = 1) | 44 |
| Code unik (code + CodeSystem) | 38 |
| Code SP (`http://terminology.kemkes.go.id/sp`) | 11 |
| Variabel BQ (unik) | 34 |
| Variabel raw (variabel dictionary; belum ada file mentah) | 34 |

## Payload

| # | Baris | Resource | Code pembeda | Display | Variabel BQ → Path (baris) |
|---|---|---|---|---|---|
| 1 | 2–31 | Patient | – | – | `nik` → `Patient.identifier.value` (4)<br>`nama` → `Patient.name.use` (5)<br>`tanggal_lahir` → `Patient.birthDate` (7)<br>`provinsi` → `Patient.address.state` (11)<br>`provinsi` → `Patient.address.extension.extension.valueCode` (14)<br>`kabupaten_kota` → `Patient.address.city` (15)<br>`kabupaten_kota` → `Patient.address.extension.extension.valueCode` (18)<br>`kecamatan` → `Patient.address.district` (19)<br>`kecamatan` → `Patient.address.extension.extension.valueCode` (22)<br>`desa_kelurahan` → `Patient.address.extension.extension.valueCode` (25)<br>`dusun_rw` → `Patient.address.extension.extension.valueCode` (28)<br>`rt` → `Patient.address.extension.extension.valueCode` (31) |
| 2 | 32–39 | Group | – | – | `kki` → `Group.identifier.system` (32)<br>`kki` → `Group.identifier.value` (33)<br>`no_keluarga` → `Group.identifier.system` (38)<br>`no_keluarga` → `Group.identifier.value` (39) |
| 3 | 40–68 | Encounter | – | – | `mutasi` → `Encounter.identifier.system` (40)<br>`mutasi` → `Encounter.identifier.value` (41)<br>`bulan_tahun_lapor` → `Encounter.identifier.system` (42)<br>`bulan_tahun_lapor` → `Encounter.identifier.value` (43)<br>`periode_lapor` → `Encounter.identifier.system` (44)<br>`periode_lapor` → `Encounter.identifier.value` (45)<br>`ingestion_timestamp` → `Encounter.period.start` (47)<br>`ingestion_timestamp` → `Encounter.period.end` (48)<br>`ingestion_timestamp` → `Encounter.statusHistory.period.start` (50)<br>`ingestion_timestamp` → `Encounter.statusHistory.period.end` (51)<br>`ingestion_timestamp` → `Encounter.statusHistory.period.start` (53)<br>`ingestion_timestamp` → `Encounter.statusHistory.period.end` (54)<br>`ingestion_timestamp` → `Encounter.statusHistory.period.start` (56)<br>`ingestion_timestamp` → `Encounter.statusHistory.period.end` (57)<br>`nama` → `Encounter.subject.display` (60) |
| 4 | 69–76 | Condition | 365470003 | Finding of family details and household composition | `ingestion_timestamp` → `Condition.recordedDate` (75)<br>`ingestion_timestamp` → `Condition.onsetDateTime` (76) |
| 5 | 77–90 | Observation | 54136-7 | Relationship to patient Family member | `hubungan_dengan_kk` → `Observation.status` (77)<br>`hubungan_dengan_kk` → `Observation.valueCodeableConcept.coding` (80)<br>`hubungan_dengan_kk` → `Observation.valueCodeableConcept.coding` (81)<br>`hubungan_dengan_kk` → `Observation.valueCodeableConcept.coding` (82)<br>`hubungan_dengan_kk` → `Observation.valueCodeableConcept.coding` (83)<br>`nama` → `Observation.subject.display` (86)<br>`ingestion_timestamp` → `Observation.effectiveDateTime` (88)<br>`ingestion_timestamp` → `Observation.issued` (89) |
| 6 | 91–102 | Observation | 424144002 | Current chronological age | `usia` → `Observation.status` (91)<br>`usia` → `Observation.valueQuantity.value` (94)<br>`nama` → `Observation.subject.display` (98)<br>`ingestion_timestamp` → `Observation.effectiveDateTime` (100)<br>`ingestion_timestamp` → `Observation.issued` (101) |
| 7 | 103–111 | Observation | 780823005 | Number of dependant children | `jumlah_anak` → `Observation.status` (103)<br>`jumlah_anak` → `Observation.valueInteger` (106)<br>`ingestion_timestamp` → `Observation.effectiveDateTime` (109)<br>`ingestion_timestamp` → `Observation.issued` (110) |
| 8 | 112–121 | Coverage | – | – | `kesertaan_jkn` → `Coverage.beneficiary.reference` (112)<br>`kesertaan_jkn` → `Coverage.payor.reference` (114)<br>`kesertaan_jkn` → `Coverage.type.coding` (115)<br>`kesertaan_jkn` → `Coverage.type.coding` (117)<br>`kesertaan_jkn` → `Coverage.type.coding` (119)<br>`kesertaan_jkn` → `Coverage.type.coding` (120)<br>`kesertaan_jkn` → `Coverage.type.text` (121) |
| 9 | 122–131 | Observation | SP001158 | Pasangan Usia Subur | `status_pus` → `Observation.status` (122)<br>`status_pus` → `Observation.valueBoolean` (125)<br>`ingestion_timestamp` → `Observation.effectiveDateTime` (129)<br>`ingestion_timestamp` → `Observation.issued` (130) |
| 10 | 132–141 | Observation | 82810-3 | Pregnancy status | `status_hamil` → `Observation.status` (132)<br>`status_hamil` → `Observation.valueCodeableConcept.coding` (135)<br>`status_hamil` → `Observation.valueCodeableConcept.coding` (136)<br>`ingestion_timestamp` → `Observation.effectiveDateTime` (139)<br>`ingestion_timestamp` → `Observation.issued` (140) |
| 11 | 142–168 | Observation | 8659-5 | Birth control method - Reported | `kesertaan_berkb_pus_peserta_kb_metode_kontrasepsi` → `Observation.status` (142)<br>`kesertaan_berkb_pus_peserta_kb_metode_kontrasepsi` → `Observation.valueCodeableConcept.coding` (145)<br>`kesertaan_berkb_pus_peserta_kb_metode_kontrasepsi` → `Observation.valueCodeableConcept.coding` (146)<br>`kesertaan_berkb_pus_peserta_kb_metode_kontrasepsi` → `Observation.valueCodeableConcept.coding` (147)<br>`kesertaan_berkb_pus_peserta_kb_metode_kontrasepsi` → `Observation.valueCodeableConcept.coding` (148)<br>`kesertaan_berkb_pus_peserta_kb_metode_kontrasepsi` → `Observation.valueCodeableConcept.coding` (149)<br>`kesertaan_berkb_pus_peserta_kb_metode_kontrasepsi` → `Observation.valueCodeableConcept.coding` (150)<br>`kesertaan_berkb_pus_peserta_kb_metode_kontrasepsi` → `Observation.valueCodeableConcept.coding` (151)<br>`kesertaan_berkb_pus_peserta_kb_metode_kontrasepsi` → `Observation.valueCodeableConcept.coding` (152)<br>`kesertaan_berkb_pus_peserta_kb_metode_kontrasepsi` → `Observation.valueCodeableConcept.coding` (153)<br>`kesertaan_berkb_pus_peserta_kb_metode_kontrasepsi` → `Observation.valueCodeableConcept.coding` (154)<br>`kesertaan_berkb_pus_peserta_kb_metode_kontrasepsi` → `Observation.dataAbsentReason.coding` (155)<br>`ingestion_timestamp` → `Observation.effectiveDateTime` (158)<br>`ingestion_timestamp` → `Observation.issued` (159)<br>`kesertaan_berkb_pus_peserta_kb_jalur_pelayanan` → `Observation.component.code.coding` (161)<br>`kesertaan_berkb_pus_peserta_kb_jalur_pelayanan` → `Observation.component.valueCodeableConcept.coding` (162)<br>`kesertaan_berkb_pus_peserta_kb_jalur_pelayanan` → `Observation.component.valueCodeableConcept.coding` (163)<br>`kesertaan_berkb_pus_peserta_kb_jalur_pelayanan` → `Observation.component.valueCodeableConcept.coding` (164)<br>`kesertaan_berkb_pus_peserta_kb_lama_berkb_bulan` → `Observation.component.code.coding` (165)<br>`kesertaan_berkb_pus_peserta_kb_lama_berkb_bulan` → `Observation.component.valueQuantity.value` (166) |
| 12 | 169–185 | Observation | 86650-9 | Reason for no birth control use - Reported --at intake | `kesertaan_berkb_pus_bukan_peserta_kb_ingin_anak_segera_ias` → `Observation.component.code.coding` (172)<br>`kesertaan_berkb_pus_bukan_peserta_kb_ingin_anak_segera_ias` → `Observation.component.valueBoolean` (173)<br>`kesertaan_berkb_pus_bukan_peserta_kb_ingin_anak_segera_ias` → `Observation.component.valueBoolean` (174)<br>`kesertaan_berkb_pus_bukan_peserta_kb_ingin_anak_kemudian_iat` → `Observation.component.code.coding` (175)<br>`kesertaan_berkb_pus_bukan_peserta_kb_ingin_anak_kemudian_iat` → `Observation.component.valueBoolean` (176)<br>`kesertaan_berkb_pus_bukan_peserta_kb_ingin_anak_kemudian_iat` → `Observation.component.valueBoolean` (177)<br>`kesertaan_berkb_pus_bukan_peserta_kb_tidak_ingin_anak_lagi_tial` → `Observation.component.code.coding` (178)<br>`kesertaan_berkb_pus_bukan_peserta_kb_tidak_ingin_anak_lagi_tial` → `Observation.component.valueBoolean` (179)<br>`kesertaan_berkb_pus_bukan_peserta_kb_tidak_ingin_anak_lagi_tial` → `Observation.component.valueBoolean` (180)<br>`ingestion_timestamp` → `Observation.effectiveDateTime` (183)<br>`ingestion_timestamp` → `Observation.issued` (184) |
| 13 | 186–199 | Observation | SP001162 | Kelompok kegiatan Bina Keluarga Balita (BKB) | `sasaran_dan_kesertaan_dalam_poktan_bkb_keluarga_sasaran` → `Observation.component.code.coding` (189)<br>`sasaran_dan_kesertaan_dalam_poktan_bkb_keluarga_sasaran` → `Observation.component.valueBoolean` (190)<br>`sasaran_dan_kesertaan_dalam_poktan_bkb_keluarga_sasaran` → `Observation.component.valueBoolean` (191)<br>`sasaran_dan_kesertaan_dalam_poktan_bkb_kesertaan` → `Observation.component.code.coding` (192)<br>`sasaran_dan_kesertaan_dalam_poktan_bkb_kesertaan` → `Observation.component.valueBoolean` (193)<br>`sasaran_dan_kesertaan_dalam_poktan_bkb_kesertaan` → `Observation.component.valueBoolean` (194)<br>`ingestion_timestamp` → `Observation.effectiveDateTime` (197)<br>`ingestion_timestamp` → `Observation.issued` (198) |
| 14 | 200–213 | Observation | SP001163 | Kelompok kegiatan Bina Keluarga Remaja (BKR) | `sasaran_dan_kesertaan_dalam_poktan_bkr_keluarga_sasaran` → `Observation.component.code.coding` (203)<br>`sasaran_dan_kesertaan_dalam_poktan_bkr_keluarga_sasaran` → `Observation.component.valueBoolean` (204)<br>`sasaran_dan_kesertaan_dalam_poktan_bkr_keluarga_sasaran` → `Observation.component.valueBoolean` (205)<br>`sasaran_dan_kesertaan_dalam_poktan_bkr_kesertaan` → `Observation.component.code.coding` (206)<br>`sasaran_dan_kesertaan_dalam_poktan_bkr_kesertaan` → `Observation.component.valueBoolean` (207)<br>`sasaran_dan_kesertaan_dalam_poktan_bkr_kesertaan` → `Observation.component.valueBoolean` (208)<br>`ingestion_timestamp` → `Observation.effectiveDateTime` (211)<br>`ingestion_timestamp` → `Observation.issued` (212) |
| 15 | 214–227 | Observation | SP001164 | Kelompok kegiatan Bina Keluarga Lansia (BKL) | `sasaran_dan_kesertaan_dalam_poktan_bkl_keluarga_sasaran` → `Observation.component.code.coding` (217)<br>`sasaran_dan_kesertaan_dalam_poktan_bkl_keluarga_sasaran` → `Observation.component.valueBoolean` (218)<br>`sasaran_dan_kesertaan_dalam_poktan_bkl_keluarga_sasaran` → `Observation.component.valueBoolean` (219)<br>`sasaran_dan_kesertaan_dalam_poktan_bkl_kesertaan` → `Observation.component.code.coding` (220)<br>`sasaran_dan_kesertaan_dalam_poktan_bkl_kesertaan` → `Observation.component.valueBoolean` (221)<br>`sasaran_dan_kesertaan_dalam_poktan_bkl_kesertaan` → `Observation.component.valueBoolean` (222)<br>`ingestion_timestamp` → `Observation.effectiveDateTime` (225)<br>`ingestion_timestamp` → `Observation.issued` (226) |
| 16 | 228–238 | Observation | SP001165 | Kelompok kegiatan Usaha Peningkatan Pendapatan Keluarga Akseptor (UPPKA) | `sasaran_dan_kesertaan_dalam_poktan_uppka_kesertaan` → `Observation.status` (228)<br>`sasaran_dan_kesertaan_dalam_poktan_uppka_kesertaan` → `Observation.component.code.coding` (231)<br>`sasaran_dan_kesertaan_dalam_poktan_uppka_kesertaan` → `Observation.component.valueBoolean` (232)<br>`sasaran_dan_kesertaan_dalam_poktan_uppka_kesertaan` → `Observation.component.valueBoolean` (233)<br>`ingestion_timestamp` → `Observation.effectiveDateTime` (236)<br>`ingestion_timestamp` → `Observation.issued` (237) |

### Payload per resource

| Resource | Jumlah |
|---|---|
| Observation | 11 |
| Patient | 1 |
| Group | 1 |
| Encounter | 1 |
| Condition | 1 |
| Coverage | 1 |
| **Total** | **16** |

## Code

| # | Baris | Resource | Path | Code | Display | CodeSystem |
|---|---|---|---|---|---|---|
| 1 | 71 | Condition | `Condition.code.coding` | 365470003 | Finding of family details and household composition | http://snomed.info/sct |
| 2 | 79 | Observation | `Observation.code.coding` | 54136-7 | Relationship to patient Family member | http://loinc.org |
| 3 | 80 | Observation | `Observation.valueCodeableConcept.coding` | SP001157 | Kepala Keluarga | http://terminology.kemkes.go.id/sp |
| 4 | 81 | Observation | `Observation.valueCodeableConcept.coding` | WIFE | wife | http://terminology.hl7.org/CodeSystem/v3-RoleCode |
| 5 | 82 | Observation | `Observation.valueCodeableConcept.coding` | CHILD | child | http://terminology.hl7.org/CodeSystem/v3-RoleCode |
| 6 | 83 | Observation | `Observation.valueCodeableConcept.coding` | 74964007 | Other | http://snomed.info/sct |
| 7 | 93 | Observation | `Observation.code.coding` | 424144002 | Current chronological age | http://snomed.info/sct |
| 8 | 105 | Observation | `Observation.code.coding` | 780823005 | Number of dependant children | http://snomed.info/sct |
| 9 | 124 | Observation | `Observation.code.coding` | SP001158 | Pasangan Usia Subur | http://terminology.kemkes.go.id/sp |
| 10 | 134 | Observation | `Observation.code.coding` | 82810-3 | Pregnancy status | http://loinc.org |
| 11 | 135 | Observation | `Observation.valueCodeableConcept.coding` | LA15173-0 | Pregnant | http://loinc.org |
| 12 | 136 | Observation | `Observation.valueCodeableConcept.coding` | LA26683-5 | Not pregnant | http://loinc.org |
| 13 | 144 | Observation | `Observation.code.coding` | 8659-5 | Birth control method - Reported | http://loinc.org |
| 14 | 145 | Observation | `Observation.valueCodeableConcept.coding` | LA6524-8 | Oral contraceptive pill | http://loinc.org |
| 15 | 146 | Observation | `Observation.valueCodeableConcept.coding` | 237122005 | Lactational amenorrhea | http://snomed.info/sct |
| 16 | 147 | Observation | `Observation.valueCodeableConcept.coding` | LA6525-5 | Injectable/implantable hormone | http://loinc.org |
| 17 | 148 | Observation | `Observation.valueCodeableConcept.coding` | LA6527-1 | Intrauterine device | http://loinc.org |
| 18 | 149 | Observation | `Observation.valueCodeableConcept.coding` | SP000097 | Implan | http://terminology.kemkes.go.id/sp |
| 19 | 150 | Observation | `Observation.valueCodeableConcept.coding` | LA6523-0 | Condom | http://loinc.org |
| 20 | 151 | Observation | `Observation.valueCodeableConcept.coding` | 22523008 | Vasectomy | http://snomed.info/sct |
| 21 | 152 | Observation | `Observation.valueCodeableConcept.coding` | 77543007 | Ligation of fallopian tube | http://snomed.info/sct |
| 22 | 153 | Observation | `Observation.valueCodeableConcept.coding` | LA14551-8 | Rhythm/natural family planning | http://loinc.org |
| 23 | 154 | Observation | `Observation.valueCodeableConcept.coding` | LA137-2 | None | http://loinc.org |
| 24 | 155 | Observation | `Observation.dataAbsentReason.coding` | not-applicable | Not Applicable | http://terminology.hl7.org/CodeSystem/data-absent-reason |
| 25 | 161 | Observation | `Observation.component.code.coding` | SP001175 | Jalur Pelayanan KB | http://terminology.kemkes.go.id/sp |
| 26 | 162 | Observation | `Observation.component.valueCodeableConcept.coding` | LA27199-1 | Public sector | http://loinc.org |
| 27 | 163 | Observation | `Observation.component.valueCodeableConcept.coding` | LA27200-7 | Private sector | http://loinc.org |
| 28 | 164 | Observation | `Observation.component.valueCodeableConcept.coding` | 74964007 | Other | http://snomed.info/sct |
| 29 | 165 | Observation | `Observation.component.code.coding` | 762636008 | Duration | http://snomed.info/sct |
| 30 | 171 | Observation | `Observation.code.coding` | 86650-9 | Reason for no birth control use - Reported --at intake | http://loinc.org |
| 31 | 172 | Observation | `Observation.component.code.coding` | SP001159 | Ingin Anak Segera | http://terminology.kemkes.go.id/sp |
| 32 | 175 | Observation | `Observation.component.code.coding` | SP001160 | Ingin Anak Kemudian | http://terminology.kemkes.go.id/sp |
| 33 | 178 | Observation | `Observation.component.code.coding` | SP001161 | Tidak Ingin Anak Lagi | http://terminology.kemkes.go.id/sp |
| 34 | 188 | Observation | `Observation.code.coding` | SP001162 | Kelompok kegiatan Bina Keluarga Balita (BKB) | http://terminology.kemkes.go.id/sp |
| 35 | 189 | Observation | `Observation.component.code.coding` | C126586 | Eligible | http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl |
| 36 | 192 | Observation | `Observation.component.code.coding` | C203479 | Enrolled | http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl |
| 37 | 202 | Observation | `Observation.code.coding` | SP001163 | Kelompok kegiatan Bina Keluarga Remaja (BKR) | http://terminology.kemkes.go.id/sp |
| 38 | 203 | Observation | `Observation.component.code.coding` | C126586 | Eligible | http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl |
| 39 | 206 | Observation | `Observation.component.code.coding` | C203479 | Enrolled | http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl |
| 40 | 216 | Observation | `Observation.code.coding` | SP001164 | Kelompok kegiatan Bina Keluarga Lansia (BKL) | http://terminology.kemkes.go.id/sp |
| 41 | 217 | Observation | `Observation.component.code.coding` | C126586 | Eligible | http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl |
| 42 | 220 | Observation | `Observation.component.code.coding` | C203479 | Enrolled | http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl |
| 43 | 230 | Observation | `Observation.code.coding` | SP001165 | Kelompok kegiatan Usaha Peningkatan Pendapatan Keluarga Akseptor (UPPKA) | http://terminology.kemkes.go.id/sp |
| 44 | 231 | Observation | `Observation.component.code.coding` | C203479 | Enrolled | http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl |

### Code per CodeSystem

| CodeSystem | Jumlah |
|---|---|
| http://loinc.org | 14 |
| http://terminology.kemkes.go.id/sp | 11 |
| http://snomed.info/sct | 9 |
| http://ncicb.nci.nih.gov/xml/owl/EVS/Thesaurus.owl | 7 |
| http://terminology.hl7.org/CodeSystem/v3-RoleCode | 2 |
| http://terminology.hl7.org/CodeSystem/data-absent-reason | 1 |
| **Total** | **44** |

## Variabel di luar payload

Semua variabel BQ harus masuk ke salah satu payload. Baris dengan variabel BQ di sini = ⚠️ perlu dicek.

| Baris | Variabel BQ | Variabel dictionary | Resource | Path |
|---|---|---|---|---|
| – | – | – | – | – |
