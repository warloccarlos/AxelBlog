function deleteNote(noteId){
    fetch('/delnote',{
        method: 'POST',
        body: JSON.stringify({noteId:noteId})
    }).then((_res) => {
        window.location.href = '/';
    });
}
$('#box').focus(function(){
    $(this).animate({ width: '+=150' }, 'slow');
}).blur(function(){
    $(this).animate({ width: '-=150' }, 'slow');
});
