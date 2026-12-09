const SAMPLES = [
  {
    id: 'indie-night',
    label: 'Indie Night',
    description: 'Long artist names, big minutes number.',
    data: {
      artists: [
        'The Decemberists and the Long Avant-Garde Ensemble',
        'Snail Mail',
        'Alvvays',
        'The Strokes',
        'Fleet Foxes',
      ],
      tracks: [
        'Night Shift with the Whole Brass Section Live',
        'Party Police (feat. two long features)',
        'Dreams Tonite',
        'Ode to a Broken String Instrument',
        'Ritual Union',
      ],
      albums: ['Picaresque', 'Lush', 'Antisocialites', 'Is This It', 'Helplessness Blues'],
      minutes: '53,291',
      genre: 'Indie Folk & Dream Pop',
      genres: ['Indie Folk & Dream Pop', 'Indie Rock', 'Dream Pop', 'Folk', 'Alternative'],
      firstTrack: { title: 'Night Shift with the Whole Brass Section Live', artist: 'The Decemberists and the Long Avant-Garde Ensemble', playedAt: 1735689600, imageUrl: null },
      trackItems: [{title:'Night Shift with the Whole Brass Section Live', artist:'The Decemberists and the Long Avant-Garde Ensemble', plays:42},{title:'Party Police (feat. two long features)',artist:'Snail Mail',plays:38},{title:'Dreams Tonite',artist:'Alvvays',plays:31},{title:'Ode to a Broken String Instrument',artist:'The Strokes',plays:28},{title:'Ritual Union',artist:'Fleet Foxes',plays:24}],
      artistItems: [{name:'The Decemberists and the Long Avant-Garde Ensemble',plays:120},{name:'Snail Mail',plays:98},{name:'Alvvays',plays:88},{name:'The Strokes',plays:76},{name:'Fleet Foxes',plays:65}],
      albumItems: [{title:'Picaresque',artist:'The Decemberists',plays:55},{title:'Lush',artist:'Snail Mail',plays:50},{title:'Antisocialites',artist:'Alvvays',plays:44},{title:'Is This It',artist:'The Strokes',plays:39},{title:'Helplessness Blues',artist:'Fleet Foxes',plays:35}],
    },
  },
  {
    id: 'big-number',
    label: 'Power User',
    description: 'A massive listen count for stat overflow.',
    data: {
      artists: [
        'Radiohead',
        'Pink Floyd',
        'King Gizzard & The Lizard Wizard',
        'Beyoncé',
        'Kendrick Lamar',
      ],
      tracks: [
        'Weird Fishes / Arpeggi',
        'Echoes',
        'The River',
        'PLASTIC OFF THE SOFA',
        'Money Trees',
      ],
      albums: ['In Rainbows', 'The Dark Side of the Moon', 'Nonagon Infinity', 'Renaissance', 'good kid, m.A.A.d city'],
      minutes: '2,140,607',
      genre: 'Progressive Rock',
      genres: ['Progressive Rock', 'Psychedelic Rock', 'Art Rock', 'Hip Hop', 'R&B'],
      firstTrack: { title: 'Weird Fishes / Arpeggi', artist: 'Radiohead', playedAt: 1735776000, imageUrl: null },
      trackItems: [{title:'Weird Fishes / Arpeggi',artist:'Radiohead',plays:500},{title:'Echoes',artist:'Pink Floyd',plays:420},{title:'The River',artist:'King Gizzard & The Lizard Wizard',plays:390},{title:'PLASTIC OFF THE SOFA',artist:'Beyoncé',plays:350},{title:'Money Trees',artist:'Kendrick Lamar',plays:340}],
      artistItems: [{name:'Radiohead',plays:2100},{name:'Pink Floyd',plays:1800},{name:'King Gizzard & The Lizard Wizard',plays:1600},{name:'Beyoncé',plays:1200},{name:'Kendrick Lamar',plays:1100}],
      albumItems: [{title:'In Rainbows',artist:'Radiohead',plays:700},{title:'The Dark Side of the Moon',artist:'Pink Floyd',plays:650},{title:'Nonagon Infinity',artist:'King Gizzard & The Lizard Wizard',plays:600},{title:'Renaissance',artist:'Beyoncé',plays:540},{title:'good kid, m.A.A.d city',artist:'Kendrick Lamar',plays:500}],
    },
  },
  {
    id: 'short-names',
    label: 'Short & Sweet',
    description: 'Tight, short names and a tidy count.',
    data: {
      artists: [
        'Frank',
        'Vega',
        'Crumb',
        'Neutral Milk Hotel',
        'Faye Webster',
      ],
      tracks: [
        'Play it Cool',
        'Melt',
        'Fever',
        'In the Aeroplane',
        'Better Distractions',
      ],
      albums: ['Punisher', 'Currents', 'OK Computer', 'Rumours', 'DAMN.'],
      minutes: '4,213',
      genre: 'Lo-fi',
      genres: ['Lo-fi', 'Indie Pop', 'Bedroom Pop', 'Indie Folk', 'Alternative'],
      firstTrack: { title: 'Play it Cool', artist: 'Frank', playedAt: 1735862400, imageUrl: null },
      trackItems: [{title:'Play it Cool',artist:'Frank',plays:20},{title:'Melt',artist:'Vega',plays:18},{title:'Fever',artist:'Crumb',plays:15},{title:'In the Aeroplane',artist:'Neutral Milk Hotel',plays:13},{title:'Better Distractions',artist:'Faye Webster',plays:11}],
      artistItems: [{name:'Frank',plays:30},{name:'Vega',plays:28},{name:'Crumb',plays:25},{name:'Neutral Milk Hotel',plays:20},{name:'Faye Webster',plays:18}],
      albumItems: [{title:'Punisher',artist:'Phoebe Bridgers',plays:12},{title:'Currents',artist:'Tame Impala',plays:10},{title:'OK Computer',artist:'Radiohead',plays:9},{title:'Rumours',artist:'Fleetwood Mac',plays:8},{title:'DAMN.',artist:'Kendrick Lamar',plays:7}],
    },
  },
  {
    id: 'single-name',
    label: 'One Word',
    description: 'A single long artist name at the top.',
    data: {
      artists: [
        'Faye Webster',
        'Frankie Cosmos',
        'Weyes Blood',
        'boygenius',
        'And Their Longest Combined Band Name Here',
      ],
      tracks: [
        'Kingston',
        'Moving Out',
        'Something to Believe',
        'Me & My Dog',
        'Sunsets With the Window Down',
      ],
      albums: ['Blonde', 'Melodrama', 'Titanic Rising', 'SOS', 'Lover'],
      minutes: '12,834',
      genre: 'No genre',
      genres: [],
      firstTrack: null,
      trackItems: [{title:'Kingston',artist:'Faye Webster',plays:14},{title:'Moving Out',artist:'Frankie Cosmos',plays:12},{title:'Something to Believe',artist:'Weyes Blood',plays:11},{title:'Me & My Dog',artist:'boygenius',plays:10},{title:'Sunsets With the Window Down',artist:'And Their Longest Combined Band Name Here',plays:9}],
      artistItems: [{name:'Faye Webster',plays:22},{name:'Frankie Cosmos',plays:19},{name:'Weyes Blood',plays:17},{name:'boygenius',plays:15},{name:'And Their Longest Combined Band Name Here',plays:12}],
      albumItems: [{title:'Blonde',artist:'Frank Ocean',plays:8},{title:'Melodrama',artist:'Lorde',plays:7},{title:'Titanic Rising',artist:'Weyes Blood',plays:7},{title:'SOS',artist:'SZA',plays:6},{title:'Lover',artist:'Taylor Swift',plays:5}],
    },
  },
  {
    id: 'genre-lead',
    label: 'Genre Lead',
    description: 'An extra-long top genre label.',
    data: {
      artists: [
        'Joanna Newsom',
        'The Microphones',
        'Animal Collective',
        'Duster',
        'Grouper',
      ],
      tracks: [
        'Clover Kingdom in a Field of Dreams',
        'The Moon',
        'Asterisk',
        'Stratosphere',
        'Heavy Water',
      ],
      albums: ['Ctrl', 'Igor', 'Hounds of Love', 'Blue', 'Lemonade'],
      minutes: '87,004',
      genre: 'Experimental Folk Ambient Drone',
      genres: ['Experimental Folk Ambient Drone', 'Freak Folk', 'Drone', 'Indie Folk', 'Ambient'],
      firstTrack: { title: 'Clover Kingdom in a Field of Dreams', artist: 'Joanna Newsom', playedAt: 1736035200, imageUrl: null },
      trackItems: [{title:'Clover Kingdom in a Field of Dreams',artist:'Joanna Newsom',plays:60},{title:'The Moon',artist:'The Microphones',plays:55},{title:'Asterisk',artist:'Animal Collective',plays:49},{title:'Stratosphere',artist:'Duster',plays:45},{title:'Heavy Water',artist:'Grouper',plays:41}],
      artistItems: [{name:'Joanna Newsom',plays:100},{name:'The Microphones',plays:90},{name:'Animal Collective',plays:85},{name:'Duster',plays:80},{name:'Grouper',plays:75}],
      albumItems: [{title:'Ctrl',artist:'SZA',plays:30},{title:'Igor',artist:'Tyler, The Creator',plays:28},{title:'Hounds of Love',artist:'Kate Bush',plays:27},{title:'Blue',artist:'Joni Mitchell',plays:25},{title:'Lemonade',artist:'Beyoncé',plays:24}],
    },
  },
];

export function getSampleSamples() {
  return SAMPLES.map((sample) => ({ id: sample.id, label: sample.label, description: sample.description }));
}

export function getSampleData(id) {
  return SAMPLES.find((sample) => sample.id === id) || SAMPLES[0];
}

export { SAMPLES };
