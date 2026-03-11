import json
import openai
class IrregularitiesSummarizer:
    def __init__(self, openai_key):
        self.client= openai.OpenAI(api_key=openai_key) 


    def _summarize_irregularities(self, irregularities_str):
        system_prompt="""You are an expert in analyzing election irregularities and providing comprehensive overviews of the issues reported by election observers.
    """


        prompt=f"""
You will be given responses from election observers about irregularities at polling stations in Serbia. Your task is to analyze these responses and provide an overview of the irregularities.
First classify each irregularity based on its severity. The classification criteria is explained in the text below.
Then produce a comprehensive overview of the irregularities reported by the election observers, highlighting the most significant issues and any patterns that emerge from the data. 
The overview should have the following sections, each section should be one or two paragraphs long:

Start with a brief summary of the finidngs, Include a qualitative assessment of the overall integrity of the election process based on the reported irregularities, and any notable trends or patterns that emerge from the data.


Then talk about the most serious irregularities that were reported, that are also criminal offences. Those innclude:

Pretnji smrću, tuče, povreda, "intervencije" SNS batinaša (oni sa fantomkama i palicama),...
Organizovano zastrašivanje (batinaške grupe, blokade prilaza biračkim mestima). Otmica ili prinudno zadržavanje birača.
Uništavanje ili paljenje izbornog materijala.

Followed by other serious irregularities that were reported, but are not criminal offences, such as:
Selektivno postupanje policije ili inspekcija tokom kampanje (u smislu pozvani da intervenišu, ali se nisu pojavili).
Glasanje bez validne identifikacije,
Ubacivanje listića u kutiju ("bugarski voz" - posmatrači ga neće možda definisati kao bugarski voz, već opisno, pa ti pri kraju šaljem opis "bugarskog voza"),
Nepravilno brojanje glasova ili falsifikovanje zapisnika
Fotografisanje glasačkog listića kao dokaz glasanja,
Kupovina glasova (kada posmatrači zateknu blizu biračkog mesta podelu novca, paketa, i slično),

Followed by sistemic pressure on voters or manipulation of the will of voters, such as:
Vođenje paralelnih evidencija ko je izašao na glasanje radi pritiska (ljudi sa spiskovima koji presreću birače),
Organizovano dovoženje birača uz kontrolu njihovog glasanja (obično ih prepoznajemo po tome što više posmatrača navodi istu marku, model i boju automorila kako se više puta vraća do biračkog mesta, pa smo tako npr. 2024. imali beli kombi koji je kružio i dovozio ljude).
Korišćenje javnih resursa u kampanji (na primer, službena vozila za obilazak glasača ili biračkih mesta ili dovoženje glasača),
Neovlašćeno prisustvo lica na biračkom mestu (ljudi koji nisu došli da glasaju, koji nisu članovi biračkih odbora i koji nisu deo posmatračkih misija).

Finally, include procidure irregularities that were reported, such as:
Izostanak kontrolnog listića u kutiji ili višak biračkih listića u kutiji,
Kašnjenje u otvaranju biračkog mesta
Neadekvatno zapečaćene kutije
Predizborni materijal u blizini BM, na udaljenosti manjoj od 50m.  
Na BM nije istaknuta ili je nepravilno istaknuta grupna izborna lista.

*Bugarski voz: Prvi birač regularno dobija glasački listić, ali ga ne ubaci u kutiju nego prođe pored nje i ne ubaci ga, već ga iznese sa biračkog mesta. Taj glasački listić predaje organizovanim ljudima koji ga popune i daju drugom biraču van biračkog mesta da ubaci već popunjen glasački listić, a da im donese prazan listić koji dobije. On, dakle, na biračkom mestu ubaci taj listić u kutiju, a svoj prazan listić iznese napolje. Taj prazan listić se zatim popuni za sledećeg birača i postupak se ponavlja. Na taj način organizator prevare dobija "dokaz“ da je birač glasao po nalogu, jer mora da vrati prazan listić kao potvrdu.

Finally, include any other relevant information or insights you can gather from the data. Be sure to provide a comprehensive overview of the irregularities reported by the election observers, highlighting the most significant issues and any patterns that emerge from the data.
For each specific case mentioned, reference the ID of the irregularity, with (ref: X) where X is the ID of the irregularity.
Return references in order they were mentioned in the overview. If you mention an irregularity more than once, only include it once in the references list.
return the overview in a JSON format, with the following structure in Serbian language:
{{"overview": "your overview here",
"references": ["ID of irregularity 1", "ID of irregularity 2", ...]}}

Irregularities:
{irregularities_str}
        """
        response = self.client.chat.completions.create(
            model="gpt-4.1",
            response_format={ "type": "json_object" },
            temperature=0.01,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
                ])
        out=json.loads(response.choices[0].message.content)
        if "out" in out:
            return out["out"]
        else:
            return out
        
    def _format_irregularities(self, list_of_irregularities):
        formated_str=''
        for item in list_of_irregularities:
            formated_str+=f"""ID: {item['order_id']}, Town: {item['Grad']}. 
Number of voters without id: {item['Da li je bilo i koliko glasača koji su glasali bez lične karte ili pasoša i koliko? *Ukoliko su svi glasali sa važećim dokumentom, upišite nulu!']}
Number of votes casted in another person's name illegally: {item['Da li je bilo i koliko glasača koji su glasali umesto nekog drugog protivzakonito? *Ukoliko nije bilo onih koji su glasali umesto drugog protivzakonito, upišite nulu!']}
Number of registered voters denied a vote: {item['Da li je bilo i koliko glasača koji su upisani u birački spisak, a kojima nije dato da glasaju? *Ukoliko nije bilo ovakvih slučajeva, upišite nulu!']}
Other irregularities: {item['Da li ste primetili još neke neregularnosti na izbornom mestu? Ako jeste, napišite koje.']}\n\n
"""
        return formated_str
    
    def _expand_references(self, references_list, list_of_irregularities):
        expanded_refs=[]
        for ref in references_list:
            for item in list_of_irregularities:
                if int(item['order_id'])==int(ref):
                    expanded_refs.append(f"{ref}: {item['Grad']}, {item['Broj biračkog mesta']}")
        return expanded_refs
    
    def get_overview(self, list_of_irregularities: list[dict]):
        formated_irregularities=self._format_irregularities(list_of_irregularities)
        overview=self._summarize_irregularities(formated_irregularities)
        expanded_refs=self._expand_references(overview['references'], list_of_irregularities)
        overview['references']=expanded_refs
        return overview
        