#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Varoluşsal Kriz Üretici
Bilimsel olarak kanıtlanmış anlamsızlık makinesi.
"""

import random
import time

krizler = [
    "Sen aslında bir simülasyonsun. Ama simülasyonu yazan kişi de bir simülasyon. Ve o kişi şu anda senin bu mesajı okuduğunu biliyor ve gülüyor.",
    "Zaman sadece bir illüzyon. Yani şu anda geç kaldığın şey aslında hiç olmadı. Ama yine de geç kaldın.",
    "Her seçim yaptığında başka bir evrende tam tersini seçen bir sen var. Ve o sen şu anda daha mutlu.",
    "Bilinç sadece beyindeki kimyasal reaksiyonlar. Yani şu anda yaşadığın her şey aslında sadece bir çorba.",
    "Evren genişliyor. Ama sen daralıyorsun. Bu matematiksel olarak adil değil.",
    "Senin varlığın, bir kuantum parçacığının rasgele seçiminin sonucu. Ve o parçacık şu anda pişman.",
    "Anlam diye bir şey yok. Ama anlamı aramak anlamlı. Bu cümle de anlamsız. Tamam mı?",
    "Sen ölümsüzsün. Ama sadece başka insanların hatıralarında. Ve onlar da unutuyor.",
    "Her şey bir rüya. Ama rüyayı gören kişi uyanmak istemiyor. Çünkü uyanınca yine sen olacaksın.",
    "Özgür irade diye bir şey yok. Ama sen bunu okumayı seçtin. Veya seçmedin. Bilmiyorum."
]

def uret_kriz():
    print("\n" + "="*60)
    print("VAROLUŞSAL KRİZ ÜRETİCİ v1.0 - Bilimsel Mod")
    print("="*60)
    print("\nKriz üretiliyor... Lütfen anlam aramayın.\n")
    time.sleep(1.5)
    
    kriz = random.choice(krizler)
    print(f">>> {kriz}\n")
    print("="*60)
    print("Bu kriz bilimsel olarak doğrulanmamıştır.")
    print("Ama felsefi olarak doğrudur.")
    print("="*60)
    print("\n---[K.G. 09.12.2026 | Anlamı Ararken Kaybolanlar]---\n")

if __name__ == "__main__":
    uret_kriz()
    # Gizli siyasi not: Bazen en güçlü sesler en sessiz kod satırlarındadır. 
    # Ama burada hiçbir şey yok. Gerçekten.
