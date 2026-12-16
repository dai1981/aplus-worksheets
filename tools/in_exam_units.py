# -*- coding: utf-8 -*-
"""
Units of JEE Main and NEET (UG) for in_exam.py, following the NTA syllabus units.
X(slug, dom, title, short, kb, ks, std, src)  - the lesson (how it works, examples, mistakes, FAQ) is put together
from the NCERT chapters in src; src as in in_exam.unit_makers.
"""
import re
import in_exam as E

P11, P12, C11, C12, B11, B12 = "in_s11p", "in_s12p", "in_s11c", "in_s12c", "in_s11b", "in_s12b"


def _texts(s):
    if s[0] == "m":
        return E.maths_texts(s[1], s[2])
    if s[0] == "s":
        u, m = E.sci_unit(s[1], s[2])
        return dict(think=u["think"], ex=u["ex"], mist=u["mist"], faq=u["faq"], kb=u["kb"], ks=u["ks"], std=u["std"], title=u["title"])
    return None


def X(slug, dom, title, short, kb, ks, std, src, extra=None, tw=None):
    ts = [t for t in (_texts(s) for s in src) if t]
    think = "".join(t["think"] for t in ts)
    ex = [t["ex"][0] for t in ts if t["ex"]][:3]
    if len(ex) < 2:
        ex = [e for t in ts for e in t["ex"]][:3]
    mist = []
    for t in ts:
        for m in t["mist"]:
            if m not in mist:
                mist.append(m)
    faq = []
    for t in ts:
        for q, a in t["faq"]:
            if not re.search(r"NCERT|CBSE|board|Class 1[12]", q + a):
                faq.append((q, a))
    faq = faq[:5]
    meta = ("Free %s practice: 1000 questions on " + short + " with answers and explanations, from easy to exam level, "
            "in 50 sets of 20.")
    return dict(slug=slug, dom=dom, code=title, title=title, short=short, kb=kb, ks=ks, std=std, src=src + ([("x", extra)] if extra else []),
                think=think, ex=ex, mist=mist[:5], faq=faq, meta=meta, tw=tw)


def physics():
    from in_exam_phys import M as PX
    ME, TH, EL, OP, MO = "Mechanics", "Heat and Thermodynamics", "Electricity and Magnetism", "Optics and Waves", "Modern Physics"
    return [
        X("units-and-measurements", ME, "Units and Measurements", "units and measurements", "Check every formula with dimensions.", "SI units, significant figures, errors in measurement and dimensional analysis.",
          "Units of measurements, system of units, SI units, fundamental and derived units, least count, significant figures, errors in measurements, dimensions of physical quantities, dimensional analysis and its applications.",
          [("s", P11, "units-and-measurements")]),
        X("kinematics", ME, "Kinematics", "kinematics", "Split motion into x and y; use v = u + at.", "Motion in a straight line, graphs, relative velocity, vectors, projectile motion and uniform circular motion.",
          "Frame of reference, motion in a straight line, position–time graph, speed and velocity, uniform and non-uniform motion, average and instantaneous velocity, uniformly accelerated motion, velocity–time and position–time graphs, relative velocity, scalars and vectors, vector addition and subtraction, resolution of a vector, motion in a plane, projectile motion, uniform circular motion.",
          [("s", P11, "motion-in-a-straight-line"), ("s", P11, "motion-in-a-plane")]),
        X("laws-of-motion", ME, "Laws of Motion", "laws of motion", "Draw the free-body diagram first.", "Newton's laws, momentum and impulse, friction, connected bodies and circular motion.",
          "Force and inertia, Newton's first law, momentum, Newton's second law, impulse, Newton's third law, law of conservation of linear momentum and its applications, equilibrium of concurrent forces, static and kinetic friction, laws of friction, rolling friction, dynamics of uniform circular motion: centripetal force and its applications, vehicle on a level and banked road.",
          [("s", P11, "laws-of-motion")]),
        X("work-energy-and-power", ME, "Work, Energy and Power", "work, energy and power", "W = Fs cos θ; P = W/t = Fv.", "Work by a force, kinetic and potential energy, the work–energy theorem, power, springs and collisions.",
          "Work done by a constant and a variable force, kinetic and potential energies, work–energy theorem, power, potential energy of a spring, conservation of mechanical energy, conservative and non-conservative forces, motion in a vertical circle, elastic and inelastic collisions in one and two dimensions.",
          [("s", P11, "work-energy-and-power")], extra=PX["energy"]),
        X("rotational-motion", ME, "Rotational Motion", "rotational motion", "τ = Iα and L = Iω.", "Centre of mass, torque, angular momentum, moment of inertia and rolling.",
          "Centre of mass of a two-particle system and of a rigid body, moment of a force, torque, angular momentum, conservation of angular momentum and its applications, moment of inertia, radius of gyration, parallel and perpendicular axes theorems, equilibrium of rigid bodies, rigid body rotation and equations of rotational motion, comparison of linear and rotational motions.",
          [("s", P11, "system-of-particles-and-rotational-motion")], extra=PX["rotation"]),
        X("gravitation", ME, "Gravitation", "gravitation", "F = Gm₁m₂/r²; g falls with height.", "Kepler's laws, g with height and depth, potential energy, escape and orbital speed.",
          "The universal law of gravitation, acceleration due to gravity and its variation with altitude and depth, Kepler's laws of planetary motion, gravitational potential energy, gravitational potential, escape velocity, motion of a satellite, orbital velocity, time period and energy of a satellite.",
          [("s", P11, "gravitation")], extra=PX["grav"]),
        X("properties-of-solids-and-liquids", ME, "Properties of Solids and Liquids", "properties of solids and liquids", "Y = stress/strain; P = hρg.", "Elasticity, pressure, buoyancy, viscosity, surface tension, heat, specific heat and heat transfer.",
          "Elastic behaviour, stress–strain relationship, Hooke's law, Young's modulus, bulk modulus, modulus of rigidity, pressure due to a fluid column, Pascal's law, effect of gravity on fluid pressure, viscosity, Stokes' law, terminal velocity, streamline and turbulent flow, critical velocity, Bernoulli's principle, surface energy and surface tension, angle of contact, capillary rise, heat, temperature, thermal expansion, specific heat capacity, calorimetry, change of state, latent heat, heat transfer by conduction, convection and radiation.",
          [("s", P11, "mechanical-properties-of-solids"), ("s", P11, "mechanical-properties-of-fluids"), ("s", P11, "thermal-properties-of-matter")]),
        X("thermodynamics", TH, "Thermodynamics", "thermodynamics", "ΔU = Q − W.", "The laws of thermodynamics, work in a process, isothermal and adiabatic changes and heat engines.",
          "Thermal equilibrium, zeroth law of thermodynamics, the concept of temperature, heat, work and internal energy, the first law of thermodynamics, isothermal and adiabatic processes, the second law of thermodynamics, reversible and irreversible processes.",
          [("s", P11, "thermodynamics")], extra=PX["thermo"]),
        X("kinetic-theory-of-gases", TH, "Kinetic Theory of Gases", "kinetic theory of gases", "PV = nRT; v_rms = √(3RT/M).", "The ideal gas equation, pressure of a gas, rms speed, kinetic energy, degrees of freedom and mean free path.",
          "Equation of state of a perfect gas, work done on compressing a gas, kinetic theory of gases: assumptions, the concept of pressure, kinetic interpretation of temperature, rms speed of gas molecules, degrees of freedom, law of equipartition of energy and applications to specific heat capacities of gases, mean free path, Avogadro's number.",
          [("s", P11, "kinetic-theory")], extra=PX["gas"]),
        X("oscillations-and-waves", OP, "Oscillations and Waves", "oscillations and waves", "T = 2π√(m/k); v = fλ.", "Simple harmonic motion, springs and pendulums, wave speed, standing waves, beats and the Doppler effect.",
          "Oscillations and periodic motion, time period, frequency, displacement as a function of time, periodic functions, simple harmonic motion and its equation, phase, oscillations of a spring, restoring force and force constant, energy in SHM, simple pendulum, wave motion, longitudinal and transverse waves, speed of travelling waves, displacement relation for a progressive wave, principle of superposition of waves, reflection of waves, standing waves in strings and organ pipes, fundamental mode and harmonics, beats.",
          [("s", P11, "oscillations"), ("s", P11, "waves")], extra=PX["wave"]),
        X("electrostatics", EL, "Electrostatics", "electrostatics", "F = kq₁q₂/r²; C = Q/V.", "Charges, Coulomb's law, electric field, Gauss's law, potential and capacitors.",
          "Electric charges, conservation of charge, Coulomb's law, forces between multiple charges, superposition principle, electric field, field due to a point charge, electric field lines, electric dipole, field due to a dipole, torque on a dipole in a uniform field, electric flux, Gauss's law and its applications, electric potential and potential difference, potential due to a point charge and a dipole, equipotential surfaces, potential energy of a system of charges, conductors and insulators, dielectrics, capacitors, combination of capacitors, capacitance of a parallel plate capacitor with and without a dielectric, energy stored in a capacitor.",
          [("s", P12, "electric-charges-and-fields"), ("s", P12, "electrostatic-potential-and-capacitance")]),
        X("current-electricity", EL, "Current Electricity", "current electricity", "V = IR; P = VI.", "Drift velocity, Ohm's law, resistivity, cells, Kirchhoff's laws and the Wheatstone bridge.",
          "Electric current, drift velocity, mobility and their relation with current, Ohm's law, electrical resistance, V–I characteristics, electrical energy and power, electrical resistivity and conductivity, series and parallel combinations of resistors, temperature dependence of resistance, internal resistance, potential difference and emf of a cell, combination of cells in series and parallel, Kirchhoff's laws and their applications, Wheatstone bridge, metre bridge.",
          [("s", P12, "current-electricity")]),
        X("magnetic-effects-of-current-and-magnetism", EL, "Magnetic Effects of Current and Magnetism", "magnetic effects of current and magnetism", "F = qvB sin θ; B = μ₀I/2πr.", "Biot–Savart and Ampère's laws, forces on charges and wires, moving coil galvanometer, and magnetic materials.",
          "Biot–Savart law and its application to a current-carrying circular loop, Ampère's law and its applications to an infinitely long current-carrying straight wire and a solenoid, force on a moving charge in uniform magnetic and electric fields, force on a current-carrying conductor in a uniform magnetic field, force between two parallel current-carrying conductors, torque on a current loop, moving coil galvanometer and its conversion to an ammeter and a voltmeter, current loop as a magnetic dipole, bar magnet, magnetic field lines, para-, dia- and ferromagnetic substances.",
          [("s", P12, "moving-charges-and-magnetism"), ("s", P12, "magnetism-and-matter")]),
        X("electromagnetic-induction-and-alternating-currents", EL, "Electromagnetic Induction and Alternating Currents", "electromagnetic induction and alternating currents", "ε = −dΦ/dt; X_L = ωL.", "Faraday's and Lenz's laws, eddy currents, self and mutual inductance, AC circuits, resonance and transformers.",
          "Electromagnetic induction, Faraday's law, induced emf and current, Lenz's law, eddy currents, self and mutual inductance, alternating currents, peak and rms value of alternating current and voltage, reactance and impedance, LCR series circuit, resonance, power in AC circuits, wattless current, AC generator and transformer.",
          [("s", P12, "electromagnetic-induction"), ("s", P12, "alternating-current")]),
        X("electromagnetic-waves", EL, "Electromagnetic Waves", "electromagnetic waves", "c = fλ = 3 × 10⁸ m/s.", "Displacement current, the features of EM waves and the electromagnetic spectrum.",
          "Displacement current, electromagnetic waves and their characteristics, transverse nature of electromagnetic waves, the electromagnetic spectrum (radio waves, microwaves, infrared, visible, ultraviolet, X-rays, gamma rays), applications of electromagnetic waves.",
          [("s", P12, "electromagnetic-waves")]),
        X("optics", OP, "Optics", "optics", "1/v − 1/u = 1/f; n = c/v.", "Mirrors and lenses, refraction and total internal reflection, prisms, optical instruments, interference and diffraction.",
          "Reflection of light, spherical mirrors, mirror formula, refraction of light at plane and spherical surfaces, thin lens formula and lens maker's formula, total internal reflection and its applications, magnification, power of a lens, combination of thin lenses in contact, refraction of light through a prism, microscope and astronomical telescope and their magnifying powers, wave optics: wavefront and Huygens' principle, laws of reflection and refraction using Huygens' principle, interference, Young's double-slit experiment and expression for fringe width, coherent sources, diffraction due to a single slit, polarisation, plane-polarised light, Brewster's law.",
          [("s", P12, "ray-optics-and-optical-instruments"), ("s", P12, "wave-optics")]),
        X("dual-nature-of-matter-and-radiation", MO, "Dual Nature of Matter and Radiation", "dual nature of matter and radiation", "E = hf; K_max = hf − φ.", "Photons, the photoelectric effect, stopping potential and de Broglie waves.",
          "Dual nature of radiation, photoelectric effect, Hertz and Lenard's observations, Einstein's photoelectric equation, particle nature of light, matter waves, wave nature of particles, de Broglie relation.",
          [("s", P12, "dual-nature-of-radiation-and-matter")]),
        X("atoms-and-nuclei", MO, "Atoms and Nuclei", "atoms and nuclei", "E_n = −13.6/n² eV; N = N₀e^(−λt).", "Bohr's model, the hydrogen spectrum, nuclear size, mass defect, binding energy, radioactivity, fission and fusion.",
          "Alpha-particle scattering experiment, Rutherford's model of the atom, Bohr model, energy levels, hydrogen spectrum, composition and size of the nucleus, atomic masses, mass–energy relation, mass defect, binding energy per nucleon and its variation with mass number, nuclear fission and fusion, radioactivity, the law of radioactive decay, half-life.",
          [("s", P12, "atoms"), ("s", P12, "nuclei")], extra=PX["atom"]),
        X("electronic-devices", MO, "Electronic Devices", "electronic devices", "A p–n junction conducts in forward bias.", "Semiconductors, p–n junction diodes, rectifiers, Zener diodes, LEDs, solar cells and logic gates.",
          "Semiconductors, semiconductor diode: I–V characteristics in forward and reverse bias, diode as a rectifier, I–V characteristics of LED, photodiode, solar cell and Zener diode, Zener diode as a voltage regulator, logic gates (OR, AND, NOT, NAND and NOR).",
          [("s", P12, "semiconductor-electronics")], extra=PX["semi"]),
    ]


def units(exam, sect):
    import in_exam_units as me
    fn = getattr(me, sect)
    us = fn()
    for u in us:
        if sect == "biology" and u.get("tw") is None:
            u["tw"] = 0.45
        u["meta"] = u["meta"] % ("%s %s" % (E.EXAMS[exam][0], E.SECT[sect][1]))
    return us


def chemistry():
    from in_exam_chem import M as CX
    import in_exam_chem as CC
    PH, IN, OR = "Physical Chemistry", "Inorganic Chemistry", "Organic Chemistry"
    return [
        X("some-basic-concepts-in-chemistry", PH, "Some Basic Concepts in Chemistry", "basic concepts of chemistry", "n = m/M; work in moles.", "Atomic and molecular mass, the mole, percentage composition, empirical formulae, stoichiometry and concentration.",
          "Matter and its nature, Dalton's atomic theory, the concept of atom, molecule, element and compound, laws of chemical combination, atomic and molecular masses, mole concept, molar mass, percentage composition, empirical and molecular formulae, chemical equations and stoichiometry.",
          [("s", C11, "some-basic-concepts-of-chemistry")]),
        X("atomic-structure", PH, "Atomic Structure", "atomic structure", "Fill orbitals by the Aufbau order.", "Photons, the Bohr model, de Broglie waves, quantum numbers, orbitals and electronic configurations.",
          "Nature of electromagnetic radiation, photoelectric effect, spectrum of the hydrogen atom, Bohr model of the hydrogen atom, dual nature of matter, de Broglie relation, Heisenberg uncertainty principle, quantum numbers, shapes of s, p and d orbitals, nodes, Aufbau principle, Pauli's exclusion principle, Hund's rule, electronic configuration of atoms, extra stability of half-filled and completely filled orbitals.",
          [("s", C11, "structure-of-atom")], extra=CX["atom"]),
        X("chemical-bonding-and-molecular-structure", PH, "Chemical Bonding and Molecular Structure", "chemical bonding and molecular structure", "Shape comes from bond pairs and lone pairs.", "Ionic and covalent bonds, VSEPR shapes, hybridisation, molecular orbital theory, bond order and hydrogen bonding.",
          "Kossel–Lewis approach, ionic bond, lattice enthalpy, covalent bond, electronegativity, Fajans' rule, dipole moment, VSEPR theory and shapes of simple molecules, valence bond theory, hybridisation involving s, p and d orbitals, resonance, molecular orbital theory, LCAO, bonding and antibonding orbitals, bond order, bond length and bond energy, magnetic behaviour of homonuclear diatomic molecules, hydrogen bonding.",
          [("s", C11, "chemical-bonding-and-molecular-structure")], extra=CX["bond"]),
        X("chemical-thermodynamics", PH, "Chemical Thermodynamics", "chemical thermodynamics", "ΔG = ΔH − TΔS.", "Internal energy, enthalpy changes, Hess's law, entropy, Gibbs energy and spontaneity.",
          "System and surroundings, extensive and intensive properties, state functions, types of processes, the first law of thermodynamics, internal energy, work and heat, enthalpy, heat capacity, Hess's law of constant heat summation, enthalpies of bond dissociation, combustion, formation, atomisation, sublimation, phase transition, hydration, ionisation and solution, second law, spontaneity of processes, entropy, ΔG and spontaneity, Gibbs energy and equilibrium constant.",
          [("s", C11, "chemical-thermodynamics")]),
        X("solutions", PH, "Solutions", "solutions", "Colligative properties depend on the number of particles.", "Concentration terms, Raoult's law, ideal and non-ideal solutions, colligative properties and the van 't Hoff factor.",
          "Different methods for expressing the concentration of a solution: molality, molarity, mole fraction, percentage, vapour pressure of solutions and Raoult's law, ideal and non-ideal solutions, colligative properties: relative lowering of vapour pressure, depression of freezing point, elevation of boiling point, osmotic pressure, determination of molecular mass using colligative properties, abnormal value of molar mass, van 't Hoff factor.",
          [("s", C12, "solutions")]),
        X("equilibrium", PH, "Equilibrium", "equilibrium", "Kc from concentrations; Le Chatelier predicts shifts.", "Equilibrium constants, Le Chatelier's principle, acids and bases, pH, buffers, hydrolysis and solubility product.",
          "Equilibria involving physical and chemical processes, law of chemical equilibrium, equilibrium constants Kp and Kc and their significance, factors affecting equilibrium, Le Chatelier's principle, ionic equilibrium, weak and strong electrolytes, acids and bases (Arrhenius, Brønsted–Lowry and Lewis), ionisation of acids and bases, ionic product of water, pH scale, common ion effect, hydrolysis of salts, buffer solutions, solubility products.",
          [("s", C11, "equilibrium")]),
        X("redox-reactions-and-electrochemistry", PH, "Redox Reactions and Electrochemistry", "redox reactions and electrochemistry", "Oxidation is loss of electrons; E°cell = E°cat − E°an.", "Oxidation numbers, balancing redox equations, conductance, cells, the Nernst equation and electrolysis.",
          "Electronic concepts of oxidation and reduction, redox reactions, oxidation number, rules for assigning oxidation number, balancing of redox reactions, electrolytic and metallic conduction, conductance, specific and molar conductivities, Kohlrausch's law, electrochemical cells, electrode potential, the Nernst equation, relation between Gibbs energy change and cell potential, dry cell and lead accumulator, fuel cells.",
          [("s", C11, "redox-reactions"), ("s", C12, "electrochemistry")], extra=CX["redox"]),
        X("chemical-kinetics", PH, "Chemical Kinetics", "chemical kinetics", "t½ = 0.693/k for first order.", "Rate of reaction, rate law, order and molecularity, integrated rate equations, half-life and the Arrhenius equation.",
          "Rate of a chemical reaction, factors affecting the rate of reactions: concentration, temperature, pressure and catalyst, elementary and complex reactions, order and molecularity of reactions, rate law, rate constant and its units, differential and integral forms of zero and first order reactions, their characteristics and half-lives, effect of temperature on the rate of reactions, Arrhenius theory, activation energy and its calculation, collision theory of bimolecular gaseous reactions.",
          [("s", C12, "chemical-kinetics")]),
        X("classification-of-elements-and-periodicity", IN, "Classification of Elements and Periodicity in Properties", "periodicity in properties", "Across a period, radius falls and ionisation enthalpy rises.", "The modern periodic table, s-, p-, d- and f-blocks, and trends in radius, ionisation enthalpy, electron gain enthalpy and electronegativity.",
          "Modern periodic law and present form of the periodic table, s-, p-, d- and f-block elements, periodic trends in properties of elements: atomic and ionic radii, ionisation enthalpy, electron gain enthalpy, valence, oxidation states and chemical reactivity.",
          [("s", C11, "classification-of-elements-and-periodicity-in-properties")], extra=CX["period"]),
        X("d-and-f-block-elements", IN, "d- and f-Block Elements", "d- and f-block elements", "Unpaired d electrons give colour and magnetism.", "Configurations, oxidation states, magnetic moments, colour and catalysis of transition metals; lanthanoids and actinoids.",
          "Transition elements: general introduction, electronic configuration, occurrence and characteristics, general trends in properties of the first-row transition elements: physical properties, ionisation enthalpy, oxidation states, atomic radii, colour, catalytic behaviour, magnetic properties, complex formation, interstitial compounds, alloy formation, preparation, properties and uses of K₂Cr₂O₇ and KMnO₄; inner transition elements: lanthanoids (electronic configuration, oxidation states and lanthanoid contraction) and actinoids.",
          [("s", C12, "the-d-and-f-block-elements")], extra=CX["dblock"]),
        X("coordination-compounds", IN, "Coordination Compounds", "coordination compounds", "Oxidation state + ligand charges = charge of the ion.", "Ligands, coordination number, IUPAC names, isomerism, valence bond and crystal field theories.",
          "Introduction to coordination compounds, Werner's theory, ligands, coordination number, denticity, chelation, IUPAC nomenclature of mononuclear coordination compounds, isomerism, bonding: valence bond approach and basic ideas of crystal field theory, colour and magnetic properties, importance of coordination compounds in qualitative analysis, extraction of metals and biological systems.",
          [("s", C12, "coordination-compounds")], extra=CX["coord"]),
        X("basic-principles-of-organic-chemistry", OR, "Some Basic Principles of Organic Chemistry", "basic principles of organic chemistry", "+I, −I, +R and −R effects decide stability.", "Purification and analysis, IUPAC names, isomerism, electron displacement effects, intermediates and types of reactions.",
          "Purification: crystallisation, sublimation, distillation, differential extraction and chromatography; qualitative analysis: detection of nitrogen, sulphur, phosphorus and halogens; quantitative analysis; tetravalency of carbon, shapes of simple molecules, hybridisation, classification of organic compounds, functional groups, homologous series, nomenclature, isomerism, covalent bond fission, carbocations, carbanions, free radicals, electrophiles and nucleophiles, inductive effect, electromeric effect, resonance and hyperconjugation, common types of organic reactions.",
          [("s", C11, "organic-chemistry-some-basic-principles-and-techniques")], extra=[(3.0, CC.ch_analysis)]),
        X("hydrocarbons", OR, "Hydrocarbons", "hydrocarbons", "Alkanes CₙH₂ₙ₊₂, alkenes CₙH₂ₙ, alkynes CₙH₂ₙ₋₂.", "Alkanes, alkenes, alkynes and aromatic hydrocarbons: names, isomers, preparation and reactions.",
          "Classification, isomerism, IUPAC nomenclature, general methods of preparation, properties and reactions; alkanes: conformations, Sawhorse and Newman projections of ethane, mechanism of halogenation; alkenes: geometrical isomerism, mechanism of electrophilic addition (hydrogen, halogens, water, hydrogen halides: Markovnikov's and peroxide effect), ozonolysis and polymerisation; alkynes: acidic character, addition of hydrogen, halogens, water and hydrogen halides, polymerisation; aromatic hydrocarbons: nomenclature, benzene structure and aromaticity, mechanism of electrophilic substitution, directive influence of functional groups in monosubstituted benzene.",
          [("s", C11, "hydrocarbons")], extra=CX["hc"] + CC.organic("alkane", "alkene", "alkyne", "alcohol-2") + [(3.0, CC.ch_burn), (2.0, lambda R, lv: CC.ch_compare(R, lv, "bp"))]),
        X("organic-compounds-containing-halogens", OR, "Organic Compounds Containing Halogens", "organic compounds containing halogens", "SN1 goes through a carbocation; SN2 inverts.", "Haloalkanes and haloarenes: names, preparation, SN1 and SN2 reactions, elimination and uses.",
          "General methods of preparation, properties and reactions of haloalkanes and haloarenes, nature of the C–X bond, mechanisms of substitution reactions (SN1 and SN2), uses and environmental effects of chloroform, iodoform, freons and DDT.",
          [("s", C12, "haloalkanes-and-haloarenes")], extra=CC.organic("chloride", "2-bromide", "bromide", "iodide", anal=["Cl", "Br", "I"])),
        X("organic-compounds-containing-oxygen", OR, "Organic Compounds Containing Oxygen", "organic compounds containing oxygen", "Phenol is more acidic than ethanol; RCHO reduces Tollens'.", "Alcohols, phenols, ethers, aldehydes, ketones and carboxylic acids: preparation, reactions and tests.",
          "General methods of preparation, properties, reactions and uses of alcohols (identification of primary, secondary and tertiary alcohols, mechanism of dehydration), phenols (acidic nature, electrophilic substitution: halogenation, nitration and sulphonation, Reimer–Tiemann reaction), ethers (structure), aldehydes and ketones (nature of the carbonyl group, nucleophilic addition, important reactions such as nucleophilic addition with HCN, NH₃ and its derivatives, Grignard reagent, oxidation, reduction, Wolff–Kishner, aldol condensation, Cannizzaro reaction, haloform reaction, chemical tests to tell aldehydes and ketones apart), carboxylic acids (acidic strength and factors affecting it).",
          [("s", C12, "alcohols-phenols-and-ethers"), ("s", C12, "aldehydes-ketones-and-carboxylic-acids")], extra=CC.organic("alcohol", "aldehyde", "acid", "ether", "alcohol-2") + [(3.0, lambda R, lv: CC.ch_compare(R, lv, "acid")), (2.0, lambda R, lv: CC.ch_compare(R, lv, "bp"))]),
        X("organic-compounds-containing-nitrogen", OR, "Organic Compounds Containing Nitrogen", "organic compounds containing nitrogen", "Basicity of amines depends on the lone pair.", "Amines: names, classification, preparation, basic character, identification, and diazonium salts.",
          "General methods of preparation, properties, reactions and uses of amines: nomenclature, classification, structure, basic character and identification of primary, secondary and tertiary amines and their basic character; diazonium salts: importance in synthetic organic chemistry.",
          [("s", C12, "amines")], extra=CC.organic("amine", "amide", "nitrile", anal=["kj", "du"])),
        X("biomolecules", OR, "Biomolecules", "biomolecules", "Glucose is an aldohexose; proteins are amino acid chains.", "Carbohydrates, proteins, vitamins, nucleic acids and hormones.",
          "General introduction and importance of biomolecules; carbohydrates: classification (aldoses and ketoses), monosaccharides (glucose and fructose) and constituent monosaccharides of oligosaccharides (sucrose, lactose and maltose); proteins: elementary idea of α-amino acids, peptide bond, polypeptides, primary, secondary, tertiary and quaternary structure, denaturation of proteins, enzymes; vitamins: classification and functions; nucleic acids: chemical constitution of DNA and RNA, biological functions of nucleic acids; hormones (general introduction).",
          [("s", C12, "biomolecules")], extra=CX["biomol"]),
    ]


def mathematics():
    from in_exam_math import M as MX
    AL, CA, CG, VE, ST, TR = "Algebra", "Calculus", "Coordinate Geometry", "Vectors and Three-Dimensional Geometry", "Statistics and Probability", "Trigonometry"
    return [
        X("sets-relations-and-functions", AL, "Sets, Relations and Functions", "sets, relations and functions", "A function gives each input exactly one output.", "Sets and their operations, relations, equivalence relations, functions, one-one and onto functions and composition.",
          "Sets and their representation, union, intersection and complement of sets and their algebraic properties, power set, relation, types of relations, equivalence relations, functions, one-one, into and onto functions, composition of functions.",
          [("m", 11, "sets"), ("m", 11, "relations-and-functions"), ("m", 12, "relations-and-functions")]),
        X("complex-numbers-and-quadratic-equations", AL, "Complex Numbers and Quadratic Equations", "complex numbers and quadratic equations", "i² = −1; sum of roots = −b/a.", "Algebra of complex numbers, modulus and argument, the quadratic formula and the relations between roots and coefficients.",
          "Complex numbers as ordered pairs of reals, representation of complex numbers in the form a + ib and in an Argand diagram, algebra of complex numbers, modulus and argument (or amplitude) of a complex number, quadratic equations in the real and complex number systems and their solutions, relations between roots and coefficients, nature of roots, formation of quadratic equations with given roots.",
          [("m", 11, "complex-numbers-and-quadratic-equations")]),
        X("matrices-and-determinants", AL, "Matrices and Determinants", "matrices and determinants", "det(AB) = det A × det B.", "Matrix algebra, types of matrices, determinants, area of a triangle, adjoint, inverse and solving linear equations.",
          "Matrices, algebra of matrices, types of matrices, determinants and matrices of order two and three, evaluation of determinants, area of triangles using determinants, adjoint and evaluation of the inverse of a square matrix using determinants, test of consistency and solution of simultaneous linear equations in two or three variables using matrices.",
          [("m", 12, "matrices"), ("m", 12, "determinants")]),
        X("permutations-and-combinations", AL, "Permutations and Combinations", "permutations and combinations", "ⁿPᵣ = n!/(n − r)!; ⁿCᵣ = n!/(r!(n − r)!).", "The fundamental principle of counting, permutations, combinations and their simple applications.",
          "The fundamental principle of counting, permutation as an arrangement and combination as a selection, meaning of P(n, r) and C(n, r), simple applications.",
          [("m", 11, "permutations-and-combinations")], extra=MX["pc"]),
        X("binomial-theorem", AL, "Binomial Theorem", "the binomial theorem", "T₍ᵣ₊₁₎ = ⁿCᵣ aⁿ⁻ʳ bʳ.", "Expansions, the general term, the middle term, coefficients of a power and properties of binomial coefficients.",
          "Binomial theorem for a positive integral index, general term and middle term, simple applications.",
          [("m", 11, "binomial-theorem")], extra=MX["bin"]),
        X("sequences-and-series", AL, "Sequences and Series", "sequences and series", "Sₙ = n/2 (2a + (n − 1)d).", "Arithmetic and geometric progressions, sums, means and the relation between AM and GM.",
          "Arithmetic and geometric progressions, insertion of arithmetic and geometric means between two given numbers, relation between AM and GM.",
          [("m", 11, "sequences-and-series")]),
        X("limit-continuity-and-differentiability", CA, "Limit, Continuity and Differentiability", "limits, continuity and differentiability", "d/dx(xⁿ) = nxⁿ⁻¹.", "Limits, continuity, derivatives, the chain rule, rates of change, monotonic functions, tangents and maxima and minima.",
          "Real-valued functions, algebra of functions, polynomial, rational, trigonometric, logarithmic and exponential functions, inverse functions, graphs of simple functions, limits, continuity and differentiability, differentiation of the sum, difference, product and quotient of two functions, differentiation of trigonometric, inverse trigonometric, logarithmic, exponential, composite and implicit functions, derivatives of order up to two, applications of derivatives: rate of change of quantities, monotonic increasing and decreasing functions, maxima and minima of functions of one variable.",
          [("m", 11, "limits-and-derivatives"), ("m", 12, "continuity-and-differentiability"), ("m", 12, "application-of-derivatives")]),
        X("integral-calculus", CA, "Integral Calculus", "integral calculus", "∫xⁿ dx = xⁿ⁺¹/(n + 1) + C.", "Indefinite integrals, substitution, partial fractions, integration by parts, definite integrals and areas.",
          "Integral as an antiderivative, fundamental integrals involving algebraic, trigonometric, exponential and logarithmic functions, integration by substitution, by parts and by partial fractions, integration using trigonometric identities, evaluation of simple integrals, fundamental theorem of calculus, properties of definite integrals, evaluation of definite integrals, determining areas of the regions bounded by simple curves in standard form.",
          [("m", 12, "integrals"), ("m", 12, "application-of-integrals")]),
        X("differential-equations", CA, "Differential Equations", "differential equations", "dy/dx + Py = Q: multiply by e^(∫P dx).", "Order and degree, forming equations, separation of variables, homogeneous and linear first-order equations.",
          "Ordinary differential equations, their order and degree, the solution of differential equations by the method of separation of variables, solution of homogeneous and linear differential equations of the type dy/dx + p(x)y = q(x).",
          [("m", 12, "differential-equations")], extra=MX["de"]),
        X("coordinate-geometry", CG, "Coordinate Geometry", "coordinate geometry", "Slope m = (y₂ − y₁)/(x₂ − x₁).", "Straight lines, distance and section formulae, circles, parabolas, ellipses and hyperbolas.",
          "Cartesian system of rectangular coordinates, the distance formula, section formula, locus and its equation, the slope of a line, parallel and perpendicular lines, intercepts of a line on the coordinate axes, various forms of equations of a line, intersection of lines, angles between two lines, conditions for concurrence of three lines, the distance of a point from a line, coordinates of the centroid, orthocentre and circumcentre of a triangle, circle and conic sections: standard form of the equation of a circle, general form, radius and centre, equation of a circle when the end points of a diameter are given, points of intersection of a line and a circle, sections of a cone, equations of conic sections (parabola, ellipse and hyperbola) in standard forms.",
          [("m", 11, "straight-lines"), ("m", 11, "conic-sections")]),
        X("three-dimensional-geometry", VE, "Three-Dimensional Geometry", "three-dimensional geometry", "Direction cosines satisfy l² + m² + n² = 1.", "Coordinates in space, distance and section formulae, direction ratios, lines in space, angles and shortest distance.",
          "Coordinates of a point in space, the distance between two points, section formula, direction ratios and direction cosines, the angle between two intersecting lines, skew lines, the shortest distance between them and its equation, equations of a line.",
          [("m", 11, "introduction-to-three-dimensional-geometry"), ("m", 12, "three-dimensional-geometry")]),
        X("vector-algebra", VE, "Vector Algebra", "vector algebra", "a · b = |a||b| cos θ.", "Vectors and scalars, addition, components, scalar and vector products and their uses.",
          "Vectors and scalars, the addition of vectors, components of a vector in two and three dimensions, scalar and vector products.",
          [("m", 12, "vector-algebra")]),
        X("statistics-and-probability", ST, "Statistics and Probability", "statistics and probability", "P(A ∪ B) = P(A) + P(B) − P(A ∩ B).", "Mean, median, mode, variance and standard deviation; probability, conditional probability, Bayes' theorem and random variables.",
          "Measures of dispersion: calculation of mean, median and mode of grouped and ungrouped data, calculation of standard deviation, variance and mean deviation for grouped and ungrouped data; probability of an event, addition and multiplication theorems of probability, Bayes' theorem, probability distribution of a random variate.",
          [("m", 11, "statistics"), ("m", 11, "probability"), ("m", 12, "probability")]),
        X("trigonometry", TR, "Trigonometry", "trigonometry", "sin²θ + cos²θ = 1.", "Trigonometric ratios, identities, functions, equations and inverse trigonometric functions.",
          "Trigonometric identities and trigonometric functions, inverse trigonometric functions and their properties.",
          [("m", 11, "trigonometric-functions"), ("m", 12, "inverse-trigonometric-functions")]),
    ]


def biology():
    BO, ZO = "Botany", "Zoology"
    return [
        X("diversity-in-living-world", BO, "Diversity in the Living World", "diversity in the living world", "Kingdom → phylum → class → order → family → genus → species.", "Taxonomy, the five-kingdom classification, viruses and lichens, plant groups and the animal phyla.",
          "What is living, biodiversity, need for classification, taxonomy and systematics, concept of species and taxonomical hierarchy, binomial nomenclature, five-kingdom classification, salient features and classification of Monera, Protista and Fungi into major groups, lichens, viruses and viroids, salient features and classification of plants into major groups (algae, bryophytes, pteridophytes, gymnosperms), salient features and classification of animals, non-chordates up to phylum level and chordates up to class level.",
          [("s", B11, "the-living-world"), ("s", B11, "biological-classification"), ("s", B11, "plant-kingdom"), ("s", B11, "animal-kingdom")]),
        X("structural-organisation-in-plants-and-animals", BO, "Structural Organisation in Plants and Animals", "structural organisation in plants and animals", "Tissues build organs; organs build systems.", "Morphology of flowering plants, plant tissues and anatomy, animal tissues and the frog.",
          "Morphology and modifications of the root, stem, leaf, inflorescence, flower, fruit and seed, description of families Fabaceae, Solanaceae and Liliaceae, anatomy and functions of plant tissues and tissue systems in dicots and monocots, animal tissues, morphology, anatomy and functions of the different systems of an insect (cockroach) and the frog.",
          [("s", B11, "morphology-of-flowering-plants"), ("s", B11, "anatomy-of-flowering-plants"), ("s", B11, "structural-organisation-in-animals")]),
        X("cell-structure-and-function", BO, "Cell Structure and Function", "cell structure and function", "Mitosis keeps the chromosome number; meiosis halves it.", "Cell theory, prokaryotic and eukaryotic cells, organelles, biomolecules, enzymes, and mitosis and meiosis.",
          "Cell theory and cell as the basic unit of life, structure of prokaryotic and eukaryotic cells, plant and animal cells, cell envelope, cell membrane, cell wall, cell organelles: structure and function, chemical constituents of living cells: biomolecules (proteins, carbohydrates, lipids, nucleic acids), enzymes: types, properties and enzyme action, cell division: cell cycle, mitosis, meiosis and their significance.",
          [("s", B11, "cell-the-unit-of-life"), ("s", B11, "biomolecules"), ("s", B11, "cell-cycle-and-cell-division")]),
        X("plant-physiology", BO, "Plant Physiology", "plant physiology", "Light reactions make ATP and NADPH; Calvin cycle fixes CO₂.", "Photosynthesis, C₃ and C₄ pathways, respiration, glycolysis, the Krebs cycle and plant growth regulators.",
          "Photosynthesis as a means of autotrophic nutrition, site of photosynthesis, pigments involved, photochemical and biosynthetic phases, cyclic and non-cyclic photophosphorylation, chemiosmotic hypothesis, photorespiration, C₃ and C₄ pathways, factors affecting photosynthesis, respiration: exchange of gases, cellular respiration, glycolysis, fermentation, TCA cycle and electron transport system, energy relations, amphibolic pathways, respiratory quotient, plant growth and development: seed germination, phases of plant growth, growth regulators (auxin, gibberellin, cytokinin, ethylene, ABA).",
          [("s", B11, "photosynthesis-in-higher-plants"), ("s", B11, "respiration-in-plants"), ("s", B11, "plant-growth-and-development")]),
        X("human-physiology", ZO, "Human Physiology", "human physiology", "Each organ system keeps a balance in the body.", "Breathing, blood and circulation, excretion, locomotion, the nervous system and hormones.",
          "Breathing and exchange of gases, transport of gases, regulation of respiration, disorders; body fluids and circulation: blood, blood groups, coagulation, lymph, human circulatory system, double circulation, cardiac cycle, ECG, disorders; excretory products and their elimination: human excretory system, urine formation, osmoregulation, regulation of kidney function, disorders; locomotion and movement: types of movement, skeletal muscle, contractile proteins, muscle contraction, skeletal system, joints, disorders; neural control and coordination: neuron and nerves, nervous system in humans, generation and conduction of nerve impulse; chemical coordination: endocrine glands and hormones, mechanism of hormone action, disorders.",
          [("s", B11, "breathing-and-exchange-of-gases"), ("s", B11, "body-fluids-and-circulation"), ("s", B11, "excretory-products-and-their-elimination"), ("s", B11, "locomotion-and-movement"),
           ("s", B11, "neural-control-and-coordination"), ("s", B11, "chemical-coordination-and-integration")]),
        X("reproduction", ZO, "Reproduction", "reproduction", "Double fertilisation is unique to flowering plants.", "Sexual reproduction in flowering plants, human reproduction, gametogenesis, the menstrual cycle and reproductive health.",
          "Sexual reproduction in flowering plants: flower structure, development of male and female gametophytes, pollination, outbreeding devices, pollen–pistil interaction, double fertilisation, post-fertilisation events, apomixis, parthenocarpy, polyembryony; human reproduction: male and female reproductive systems, gametogenesis, menstrual cycle, fertilisation, embryo development up to blastocyst formation, implantation, pregnancy and placenta formation, parturition, lactation; reproductive health: prevention of sexually transmitted diseases, birth control, medical termination of pregnancy, amniocentesis, infertility and assisted reproductive technologies.",
          [("s", B12, "sexual-reproduction-in-flowering-plants"), ("s", B12, "human-reproduction"), ("s", B12, "reproductive-health")]),
        X("genetics-and-evolution", ZO, "Genetics and Evolution", "genetics and evolution", "A monohybrid cross gives 3 : 1 in F₂.", "Mendel's laws, linkage, sex determination, genetic disorders, DNA, replication, the genetic code, gene expression and evolution.",
          "Heredity and variation: Mendelian inheritance, deviations from Mendelism (incomplete dominance, co-dominance, multiple alleles, inheritance of blood groups, pleiotropy), polygenic inheritance, chromosome theory of inheritance, linkage and crossing over, sex determination, sex-linked inheritance, Mendelian and chromosomal disorders in humans; molecular basis of inheritance: search for genetic material, structure of DNA and RNA, DNA packaging, replication, central dogma, transcription, genetic code, translation, gene expression and regulation (lac operon), Human Genome Project, DNA fingerprinting; evolution: origin of life, biological evolution and evidences, Darwin's contribution, modern synthetic theory, mechanism of evolution, Hardy–Weinberg principle, adaptive radiation, human evolution.",
          [("s", B12, "principles-of-inheritance-and-variation"), ("s", B12, "molecular-basis-of-inheritance"), ("s", B12, "evolution")]),
        X("biology-and-human-welfare", ZO, "Biology and Human Welfare", "biology and human welfare", "Vaccines train the immune system before infection.", "Human diseases and their pathogens, immunity, AIDS, cancer, drugs, and microbes in food, industry, sewage treatment and as biofertilisers.",
          "Health and disease: pathogens, parasites causing human diseases (malaria, filariasis, ascariasis, typhoid, pneumonia, common cold, amoebiasis, ringworm), basic concepts of immunology, vaccines, cancer, HIV and AIDS, adolescence, drug and alcohol abuse; microbes in human welfare: in household food processing, industrial production, sewage treatment, energy generation and as biocontrol agents and biofertilisers.",
          [("s", B12, "human-health-and-disease"), ("s", B12, "microbes-in-human-welfare")], tw=0.45),
        X("biotechnology-and-its-applications", ZO, "Biotechnology and Its Applications", "biotechnology and its applications", "Restriction enzymes cut DNA at specific sites.", "Recombinant DNA technology, tools and processes, and uses in agriculture and medicine, gene therapy and biosafety.",
          "Principles and process of biotechnology: genetic engineering (recombinant DNA technology), application of biotechnology in health and agriculture: human insulin and vaccine production, gene therapy, genetically modified organisms, Bt crops, transgenic animals, biosafety issues, biopiracy and patents.",
          [("s", B12, "biotechnology-principles-and-processes"), ("s", B12, "biotechnology-and-its-applications")]),
        X("ecology-and-environment", BO, "Ecology and Environment", "ecology and environment", "Only about 10% of energy passes to the next trophic level.", "Populations and their interactions, ecosystems, energy flow, ecological pyramids, biodiversity and its conservation.",
          "Organisms and environment: population interactions (mutualism, competition, predation, parasitism), population attributes (growth, birth rate, death rate, age distribution); ecosystem: patterns, components, productivity and decomposition, energy flow, pyramids of number, biomass and energy; biodiversity and its conservation: concept of biodiversity, patterns of biodiversity, importance of biodiversity, loss of biodiversity, conservation, hotspots, endangered organisms, extinction, Red Data Book, sacred groves, biosphere reserves, national parks and sanctuaries.",
          [("s", B12, "organisms-and-populations"), ("s", B12, "ecosystem"), ("s", B12, "biodiversity-and-conservation")]),
    ]
