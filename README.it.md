<img src="https://raw.githubusercontent.com/stefanodr/ha-omoda-obd/main/custom_components/omoda_obd/brand/icon@2x.png" alt="Omoda OBD" width="128">

# Omoda OBD per Home Assistant

[English](README.md)

Riceve i dati di un'auto Omoda dall'app Android **Omoda OBD** (adattatore OBD2 Bluetooth LE) e crea in Home Assistant i sensori e la posizione dell'auto.

Progetto non ufficiale, non affiliato a Omoda o Chery. Provato solo su Omoda 5 HEV.

> L'app Android sarà pubblicata a parte. L'integrazione accetta comunque qualsiasi client che invii il formato descritto nel README inglese.

## Installazione

Richiede Home Assistant 2026.3 o successivo.

**Da HACS** (quando l'integrazione sarà nell'elenco predefinito): apri HACS, cerca **Omoda OBD**, scaricala e riavvia Home Assistant.

**Come repository personalizzato** (fino ad allora):

1. HACS → ⋮ → *Repository personalizzati*
2. Repository: `https://github.com/stefanodr/ha-omoda-obd`, tipo: *Integrazione*
3. Cerca **Omoda OBD**, scaricala e riavvia Home Assistant.

## Configurazione

1. *Impostazioni → Dispositivi e servizi → Aggiungi integrazione → Omoda OBD*
2. Scegli il nome del veicolo. Il prefisso delle entità è facoltativo.
3. Copia nell'app l'indirizzo mostrato.

L'indirizzo è segreto: chi lo conosce può inviare dati. Con Nabu Casa funziona fuori casa senza aprire porte. Per rivederlo usa *Riconfigura* sull'integrazione.

## Entità

- Un sensore per ogni valore, creato quando arriva la prima volta. Gli ultimi valori restano dopo il riavvio.
- Un `device_tracker` con la posizione dell'auto.

Puoi rinominare le entità: non vengono mai ripristinate.

### Se arrivi dall'integrazione Torque

Per mantenere gli stessi ID (storico, plance, automazioni): prima rimuovi l'integrazione Torque, poi aggiungi questa con prefisso `torque_vehicle`.
